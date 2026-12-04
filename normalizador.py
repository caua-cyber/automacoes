import json
import re

import numpy as np
import pandas as pd

# Mesmas categorias do scraper em que "preço por volume/peso" faz sentido.
CATEGORIAS_COM_VOLUME = {
    "Alimentos e Bebidas",
    "Beleza e Cuidado Pessoal",
    "Pet Shop",
    "Saúde",
    "Bebês",
    "Agro",
    "Acessórios para Veículos",
}


class Normalizer:
    def __init__(self, caminho_csv, apenas_brasil=True):
        self.caminho_csv = caminho_csv
        self.apenas_brasil = apenas_brasil
        self.colunas_removidas = []

    # ------------------------------------------------------------------ leitura
    def construction(self):
        df = pd.read_csv(self.caminho_csv)
        # remove o índice do pandas salvo por engano ("Unnamed: 0")
        df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
        return df

    # ------------------------------------------------------------------ limpeza
    def remover_colunas_vazias(self, df):
        antes = set(df.columns)
        df = df.dropna(axis=1, how="all")
        self.colunas_removidas = sorted(antes - set(df.columns))
        return df

    @staticmethod
    def _vendas_para_int(texto):
        """'+250mil vendidos' -> 250000 | '+10 mil vendidos' -> 10000 | '+1000 vendidos' -> 1000"""
        if not isinstance(texto, str):
            return np.nan
        m = re.search(r"(\d+(?:[.,]\d+)?)\s*(mil|mi|k)?", texto, re.IGNORECASE)
        if not m:
            return np.nan
        valor = float(m.group(1).replace(".", "").replace(",", "."))
        sufixo = (m.group(2) or "").lower()
        if sufixo in ("mil", "k"):
            valor *= 1_000
        elif sufixo == "mi":
            valor *= 1_000_000
        return int(valor)

    def corrigir_vendas(self, df):
        if "vendas_visiveis_texto" in df.columns:
            df["vendas_visiveis"] = df["vendas_visiveis_texto"].apply(self._vendas_para_int)
        return df

    def corrigir_precos(self, df):
        # Pix só é plausível se estiver entre 30% e 100% do preço exibido.
        if {"preco_pix", "preco_exibido"} <= set(df.columns):
            invalido = ~(
                (df["preco_pix"] >= 0.3 * df["preco_exibido"])
                & (df["preco_pix"] <= df["preco_exibido"] * 1.001)
            )
            df.loc[invalido & df["preco_pix"].notna(), "preco_pix"] = np.nan

        # Preço de referência nunca deve ser o preço riscado (original) quando existe o exibido.
        if {"preco_referencia", "preco_original", "preco_exibido"} <= set(df.columns):
            usou_original = (
                (df["preco_referencia"] == df["preco_original"])
                & df["preco_exibido"].notna()
                & (df["preco_exibido"] < df["preco_original"])
            )
            df.loc[usou_original, "preco_referencia"] = df.loc[usou_original, "preco_exibido"]
        return df

    def corrigir_volume(self, df):
        # Fora das categorias de volume (ex.: mouse), "2.4g" é GHz e não gramas.
        if "categoria_selecionada" in df.columns:
            sem_volume = ~df["categoria_selecionada"].isin(CATEGORIAS_COM_VOLUME)
            for col in ("volume_valor", "volume_unidade", "preco_por_unidade",
                        "preco_por_unidade_base", "volume_aviso"):
                if col in df.columns:
                    df.loc[sem_volume, col] = np.nan
            if "volume_ambiguo" in df.columns:
                df.loc[sem_volume, "volume_ambiguo"] = False
        return df

    def ajustar_tipos(self, df):
        for col in ("total_avaliacoes", "total_perguntas", "vendas_visiveis",
                    "parcelas_qtd", "posicao_organica"):
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
        if "coletado_em" in df.columns:
            df["coletado_em"] = pd.to_datetime(df["coletado_em"], errors="coerce")
        return df

    # ------------------------------------------------------------------ comentários
    @staticmethod
    def _parse_json(valor):
        if not isinstance(valor, str) or not valor.strip():
            return []
        try:
            return json.loads(valor)
        except json.JSONDecodeError:
            return []

    @staticmethod
    def _separar_pais_data(data):
        """'Brasil Há 1 semana' -> ('Brasil', 'Há 1 semana')"""
        if not isinstance(data, str):
            return None, None
        m = re.match(r"^(.+?)\s+(H[áa]\s.*)$", data.strip())
        if m:
            return m.group(1), m.group(2)
        return None, data.strip()

    def montar_comentarios(self, df):
        """Um DataFrame só de comentários (1 linha por comentário), ligado ao anúncio."""
        if "avaliacoes_detalhadas" not in df.columns:
            return pd.DataFrame()

        linhas = []
        for _, linha in df.iterrows():
            for c in self._parse_json(linha["avaliacoes_detalhadas"]):
                pais = c.get("pais")
                data = c.get("data")
                if not pais:  # arquivos antigos traziam o país colado na data
                    pais, data = self._separar_pais_data(data)
                linhas.append({
                    "anuncio_id": linha.get("anuncio_id"),
                    "produto_id": linha.get("produto_id"),
                    "titulo": linha.get("titulo"),
                    "pais": pais,
                    "data": data,
                    "nota": c.get("nota"),
                    "texto": re.sub(r"\s+", " ", c.get("texto", "")).strip(),
                })

        comentarios = pd.DataFrame(linhas)
        if comentarios.empty:
            return comentarios
        if self.apenas_brasil:
            comentarios = comentarios[comentarios["pais"].fillna("Brasil") == "Brasil"]
        return comentarios.drop_duplicates(subset=["anuncio_id", "texto"]).reset_index(drop=True)

    # ------------------------------------------------------------------ pipeline
    def normalizador(self):
        df = self.construction()
        df = self.corrigir_vendas(df)
        df = self.corrigir_precos(df)
        df = self.corrigir_volume(df)
        df = self.remover_colunas_vazias(df)
        df = self.ajustar_tipos(df)
        return df


if __name__ == "__main__":
    instancia = Normalizer("ml_por_categoria_inform_tica_monitores_e_acess_rios_mouse.csv")
    df = instancia.normalizador()
    comentarios = instancia.montar_comentarios(df)

    print("Colunas removidas (100% vazias):", instancia.colunas_removidas)
    print(df.head())
    print(f"\n{len(comentarios)} comentários")
    print(comentarios.head())
