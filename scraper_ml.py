import csv
import json
import random
import re
import time
import urllib.parse
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

TEXTOS_PROIBIDOS_VENDEDOR: Tuple[str, ...] = (
    "ver meios de pagamento",
    "meios de pagamento",
    "calcular frete",
    "ver mais",
    "saiba mais",
    "adicionar ao carrinho",
    "comprar agora",
    "devolução grátis",
    "garantia",
    "ver loja",
)

# Só estas categorias têm sentido em "preço por unidade de volume/peso".
# Em eletrônicos, "2.4g" é 2,4 GHz e não gramas, por exemplo.
CATEGORIAS_COM_VOLUME = {
    "Alimentos e Bebidas",
    "Beleza e Cuidado Pessoal",
    "Pet Shop",
    "Saúde",
    "Bebês",
    "Agro",
    "Acessórios para Veículos",
}

CATEGORIAS_ML: Dict[str, List[str]] = {
    "Acessórios para Veículos": [
        "Aces. de Carros e Caminhonetes",
        "Aces. de Motos e Quadriciclos",
        "Acessórios Náuticos",
        "Acessórios de Linha Pesada",
        "Ferramentas para Veículos",
        "GNV",
        "Limpeza Automotiva",
        "Lubrificantes e Fluidos",
        "Motos",
        "Navegadores GPS para Vehículos",
        "Outros",
        "Performance",
        "Peças Náuticas",
        "Peças de Carros e Caminhonetes",
        "Peças de Linha Pesada",
        "Peças de Motos e Quadriciclos",
        "Pneus e Acessórios",
        "Rodas",
        "Segurança Veicular",
        "Serviços Programados",
        "Som Automotivo",
        "Tags de Pagamento de Pedágio",
        "Tuning",
    ],
    "Agro": [
        "Agricultura de Precisão",
        "Animais",
        "Apicultura",
        "Armezenamento",
        "Energia Renovável",
        "Ferramentas de Trabalho",
        "Fertilizantes",
        "Infra-estrutura Rural",
        "Insumos Agrícolas",
        "Insumos Gadeiros",
        "Irrigação",
        "Lubrificantes e Fluidos",
        "Maquinaria Agrícola",
        "Máquinas Forrageiras",
        "Outros",
        "Peças Maquinaria Agrícola",
        "Produçao Animal",
        "Proteção de Culturas",
        "Sementes Agrícolas",
    ],
    "Alimentos e Bebidas": [
        "Bebidas",
        "Comida Preparada",
        "Congelados",
        "Frescos",
        "Kefir",
        "Mercearia",
        "Outros",
    ],
    "Pet Shop": [
        "Anfíbios e Répteis",
        "Aves e Acessórios",
        "Botas",
        "Capas de chuva",
        "Cavalos",
        "Cintos de segurança",
        "Coelhos",
        "Coleiras",
        "Cortadores de Unhas",
        "Creme Dental",
        "Cuidados com os Ouvidos",
        "Cães",
        "Escovas e Pentes",
        "Fraldas",
        "Gaiolas para Animais",
        "Gatos",
        "Guias para Animais",
        "Insetos",
        "Laços",
        "Limpadores Oculares",
        "Outros",
        "Peixes",
        "Petiscos para Animais",
        "Recipiente para Ração",
        "Repelentes Ultrassônicos",
        "Roedores",
        "Roupas de Inverno",
        "Sabonete",
    ],
    "Antiguidades e Coleções": [
        "Antiguidades",
        "Bandeiras",
        "Colecionáveis de Esportes",
        "Cédulas e Moedas",
        "Esculturas",
        "Filatelia",
        "Militaria e Afins",
        "Outras Antiguidades",
        "Pôsteres",
    ],
    "Arte, Papelaria e Armarinho": [
        "Arte e Trabalhos Manuais",
        "Artigos de Armarinho",
        "Materiais Escolares",
        "Outros",
    ],
    "Bebês": [
        "Alimentação e Amamentação",
        "Alimentos para Bebês",
        "Andadores e Mini Veículos",
        "Banho do Bebê",
        "Brinquedos para Bebês",
        "Cercadinho",
        "Chupetas e Mordedores",
        "Higiene e Cuidados com o Bebê",
        "Maternidade",
        "Outros",
        "Passeio do Bebê",
        "Quarto do Bebê",
        "Roupas de Bebê",
        "Saúde do Bebê",
        "Segurança para Bebê",
    ],
    "Beleza e Cuidado Pessoal": [
        "Artefatos para Cabelo",
        "Artigos para Cabeleireiros",
        "Barbearia",
        "Cuidados com a Pele",
        "Cuidados com o Cabelo",
        "Depilação",
        "Farmácia",
        "Higiene Pessoal",
        "Manicure e Pedicure",
        "Maquiagem",
        "Outros",
        "Perfumes",
        "Tratamentos de Beleza",
    ],
    "Brinquedos e Hobbies": [
        "Anti-stress e Engenho",
        "Ar Livre e Playground",
        "Artes e Atividades",
        "Bonecos e Bonecas",
        "Brinquedos Eletrônicos",
        "Brinquedos de Faz de Conta",
        "Brinquedos de Montar",
        "Brinquedos de Pegadinhas",
        "Brinquedos de Praia e Piscina",
        "Brinquedos para Bebês",
        "Casinhas e Barracas",
        "Fantoches e Marionetas",
        "Hobbies",
        "Instrumentos Musicais",
        "Jogos de Salão",
        "Jogos de Tabuleiro e Cartas",
        "Lançadores de Brinquedo",
        "Mesas e Cadeiras",
        "Mini Veículos e Bicicletas",
        "Miniaturas",
        "Outros",
        "Patins e Skates",
        "Pelúcias",
        "Piscinas de Bolas e Infláveis",
        "Veículos de Brinquedo",
        "Álbuns e Figurinhas",
    ],
    "Calçados, Roupas e Bolsas": [
        "Acessórios de Moda",
        "Agasalhos",
        "Bermudas e Shorts",
        "Blusas",
        "Calçados",
        "Calças",
        "Camisas",
        "Camisetas e Regatas",
        "Indumentária Laboral e Escolar",
        "Kimonos",
        "Kits de Conjuntos de Roupa",
        "Leggings",
        "Macacão",
        "Malas e Bolsas",
        "Moda Fitness",
        "Moda Praia",
        "Moda Íntima e Lingerie",
        "Outros",
        "Roupas para Bebês",
        "Saias",
        "Ternos",
        "Vestidos",
    ],
    "Câmeras e Acessórios": [
        "Acessórios para Câmeras",
        "Cabos",
        "Câmeras",
        "Drones e Acessórios",
        "Equipamento de Revelação",
        "Filmadoras",
        "Instrumentos Ópticos",
        "Lentes e Filtros",
        "Outros",
        "Peças para Câmeras",
        "Álbuns e Porta-retratos",
    ],
    "Carros, Motos e Outros": [
        "Caminhões",
        "Carros Antigos",
        "Carros e Caminhonetes",
        "Consórcios",
        "Motorhomes",
        "Motos",
        "Náutica",
        "Outros Veículos",
        "Veículos Pesados",
        "Ônibus",
    ],
    "Casa, Móveis e Decoração": [
        "Banheiros",
        "Camas, Colchões e Acessórios",
        "Cozinha",
        "Cuidado da Casa e Lavanderia",
        "Enfeites e Decoração da Casa",
        "Iluminação Residencial",
        "Instalações de Móveis",
        "Jardim e Ar Livre",
        "Móveis para Casa",
        "Organização para Casa",
        "Outros",
        "Segurança para Casa",
        "Têxteis de Casa e Decoração",
    ],
    "Celulares e Telefones": [
        "Acessórios para Celulares",
        "Celulares e Smartphones",
        "Outros",
        "Peças para Celular",
        "Rádio Comunicadores",
        "Smartwatches e Acessórios",
        "Tarifadores e Cabines",
        "Telefonia Fixa e Sem Fio",
        "VoIP",
        "Óculos",
    ],
    "Construção": [
        "Aberturas",
        "Acessórios de Construção",
        "Encanamento",
        "Energia",
        "Loja das Tintas",
        "Materiais de Obra",
        "Mobiliário para Banheiros",
        "Mobiliário para Cozinhas",
        "Máquinas para Construção",
        "Outros",
        "Pisos e Rejuntes",
    ],
    "Eletrodomésticos": [
        "Ar e Ventilação",
        "Bebedouros e Purificadores",
        "Cuidado Pessoal",
        "Fornos e Fogões",
        "Lavadores",
        "Outros",
        "Pequenos Eletrodomésticos",
        "Refrigeração",
    ],
    "Eletrônicos, Áudio e Vídeo": [
        "Acessórios para TV",
        "Acessórios para Áudio e Vídeo",
        "Aparelhos DVD e Bluray",
        "Bolsas e Estojos",
        "Cabos",
        "Caixas de Sincronização HDMI",
        "Componentes Eletrônicos",
        "Controles Remotos",
        "Drones e Acessórios",
        "Media Streaming",
        "Outros Eletrônicos",
        "Peças para TV",
        "Pilhas e Carregadores",
        "Projetores e Telas",
        "Televisores",
        "Áudio",
    ],
    "Esportes e Fitness": [
        "Artes Marciais e Boxe",
        "Badminton",
        "Basquete",
        "Beisebol e Softbol",
        "Camping, Caça e Pesca",
        "Canoas, Caiaques e Infláveis",
        "Ciclismo",
        "Cotoveleiras",
        "Equitação",
        "Esgrima",
        "Esqui e Snowboard",
        "Fitness e Musculação",
        "Futebol",
        "Futebol Americano",
        "Golfe",
        "Handebol",
        "Hóquei",
        "Jogos de Salão",
        "Kitesurf",
        "Mergulho",
        "Moda Fitness",
        "Monitores Esportivos",
        "Natação",
        "Outros",
        "Paintball",
        "Parapente",
        "Patinetes e Scooters",
        "Patín e Skateboard",
        "Pilates e Yoga",
        "Rapel, Montanhismo e Escalada",
        "Rugby",
        "Slackline",
        "Suplementos e Shakers",
        "Surf e Bodyboard",
        "Tiro Esportivo",
        "Tênis",
        "Tênis, Paddle e Squash",
        "Vôlei",
        "Wakeboard e Esquí Acuático",
        "Windsurfe",
    ],
    "Ferramentas": [
        "Acessórios para Ferramentas",
        "Caixas e Organizadores",
        "Ferramentas Elétricas",
        "Ferramentas Industriais",
        "Ferramentas Manuais",
        "Ferramentas Pneumáticas",
        "Ferramentas para Jardim",
        "Medições e Instrumentação",
        "Outros",
    ],
    "Festas e Lembrancinhas": [
        "Artigos para Festas",
        "Convites",
        "Decoração de Festa",
        "Descartáveis para Festa",
        "Equipamento para Festas",
        "Espuma, Serpentinas e Confete",
        "Fantasias e Cosplay",
        "Garrafas",
        "Kits Imprimíveis para Festas",
        "Lembrancinhas",
        "Lembrancinhas para Fiestas",
        "Outros",
        "Plaquinhas para Festas",
    ],
    "Games": [
        "Acessórios para Consoles",
        "Acessórios para PC Gaming",
        "Consoles",
        "Fliperamas e Arcade",
        "Outros",
        "Peças para Consoles",
        "Video Games",
    ],
    "Imóveis": [
        "Apartamentos",
        "Casas",
        "Chácaras",
        "Fazendas",
        "Flat - Apart Hotel",
        "Galpões",
        "Lojas Comerciais",
        "Outros Imóveis",
        "Salas Comerciais",
        "Sítios",
        "Terrenos",
    ],
    "Indústria e Comércio": [
        "Arquitetura e Desenho",
        "Embalagem e Logística",
        "Equipamento Médico",
        "Equipamento para Comércios",
        "Equipamento para Escritórios",
        "Ferramentas Industriais",
        "Gastronomia e Hotelaria",
        "Gráfica e Impressão",
        "Outros",
        "Publicidade e Promoção",
        "Segurança Laboral",
        "Têxtil e Calçado",
        "Uniformes e Roupa de Trabalho",
    ],
    "Informática": [
        "Acessórios de Antiestática",
        "Acessórios para PC Gaming",
        "Armazenamento",
        "Cabos e Hubs USB",
        "Componentes para PC",
        "Conectividade e Redes",
        "Criptomoedas",
        "Estabilizadores e No Breaks",
        "Gift Cards",
        "Impressão",
        "Leitores e Scanners",
        "Limpeza de PCs",
        "Monitores e Acessórios",
        "Outros",
        "PC de Mesa",
        "Palms e Handhelds",
        "Periféricos para PC",
        "Portáteis e Acessórios",
        "Projetores e Telas",
        "Softwares",
        "Tablets e Acessórios",
    ],
    "Ingressos": [
        "Eventos Esportivos",
        "Eventos a Benefício",
        "Exposições",
        "Ingressos de Coleção",
        "Outros Ingressos",
        "Shows",
        "Teatro e Cultura",
    ],
    "Instrumentos Musicais": [
        "Baterias e Percussão",
        "Caixas de Som",
        "Equipamento para DJs",
        "Estúdio de Gravação",
        "Instrumentos de Corda",
        "Instrumentos de Sopro",
        "Metrônomos",
        "Microfones e Amplificadores",
        "Outros",
        "Partituras e Letras",
        "Pedais e Acessórios",
        "Pianos e Teclados",
    ],
    "Joias e Relógios": [
        "Acessórios Para Relógios",
        "Artigos de Joalharia",
        "Canetas e Lapiseiras de Luxo",
        "Joias e Bijuterias",
        "Outros",
        "Pedra Preciosa e Semipreciosa",
        "Piercings",
        "Porta Joias",
        "Relógios",
    ],
    "Livros, Revistas e Comics": [
        "Catálogos",
        "Ebooks",
        "Livros Físicos",
        "Outros",
        "Revistas",
    ],
    "Música, Filmes e Seriados": [
        "Conteúdo Esportivo",
        "Cursos Completos",
        "Filmes Físicos",
        "Filmes Online",
        "Música",
        "Outros",
        "Seriados",
        "Seriados Online",
        "Vídeos de Receitas e DIY",
    ],
    "Saúde": [
        "Cuidado da Saúde",
        "Equipamento Médico",
        "Massagem",
        "Mobilidade",
        "Ortopedia",
        "Outros",
        "Suplementos Alimentares",
        "Terapias Alternativas",
    ],
    "Serviços": [
        "Academia e Esportes",
        "Animais",
        "Beleza, Estética e Bem Estar",
        "Educação",
        "Festas e Eventos",
        "Gastronomia",
        "Gráficas e Impressão",
        "Lar",
        "Marketing e Internet",
        "Outros Profissionais",
        "Outros Serviços",
        "Saúde",
        "Suporte Técnico",
        "Vestuário",
        "Veículos e Transportes",
        "Viagens e Turismo",
    ],
    "Mais Categorias": [
        "Adultos",
        "Artigos para Fumadores",
        "Assinatura do MELI Plus",
        "Belongings",
        "Birutas de Vento",
        "Bundle",
        "Coberturas Estendidas",
        "Defletores de Vento",
        "Equipamento para Tatuagens",
        "Esoterismo e Ocultismo",
        "Fornos Crematórios",
        "Health",
        "Home",
        "Kits de Criminalística",
        "Licenças para Taxis",
        "Outros",
    ],
}


@dataclass
class AvaliacaoItem:
    texto: str
    nota: Optional[float] = None
    data: Optional[str] = None
    pais: Optional[str] = None


@dataclass
class AnuncioProduto:
    execucao_id: str
    coletado_em: str
    modo_extracao: str
    posicao_organica: Optional[int]
    anuncio_id: Optional[str]
    produto_id: Optional[str]

    termo_produto: str
    categoria_selecionada: str
    subclasse_selecionada: str

    titulo: Optional[str]
    moeda: str = "BRL"
    patrocinado: bool = False
    condicao: Optional[str] = None

    preco_exibido: Optional[float] = None
    preco_original: Optional[float] = None
    preco_pix: Optional[float] = None
    preco_credito_avista: Optional[float] = None
    preco_referencia: Optional[float] = None

    preco_exibido_eh_pix: Optional[bool] = None
    preco_exibido_eh_cartao: Optional[bool] = None

    parcelas_qtd: Optional[int] = None
    parcela_valor: Optional[float] = None
    parcelas_sem_juros: Optional[bool] = None
    parcelas_texto_bruto: Optional[str] = None

    marca: Optional[str] = None
    loja: Optional[str] = None

    volume_valor: Optional[float] = None
    volume_unidade: Optional[str] = None
    preco_por_unidade: Optional[float] = None
    preco_por_unidade_base: Optional[float] = None
    volume_ambiguo: bool = False
    volume_aviso: Optional[str] = None

    frete_gratis: Optional[bool] = None
    frete_texto: Optional[str] = None
    cep_prefixo_5: Optional[str] = None

    vendas_visiveis: Optional[int] = None
    vendas_visiveis_texto: Optional[str] = None
    vendas_escopo: str = "nao_identificado"

    avaliacao_media: Optional[float] = None
    total_avaliacoes: Optional[int] = None
    total_perguntas: Optional[int] = None
    avaliacoes_detalhadas: List[Dict[str, Any]] = field(default_factory=list)

    url: Optional[str] = None
    atributos_extra: Optional[Dict[str, Any]] = None


class StealthBrowser:
    def __init__(
        self,
        headless: bool = False,
        proxy: Optional[str] = None,
        debug_dir: str = "debug_ml",
        profile_dir: str = "chrome_perfil_ml",
    ):
        self.headless = headless
        self.proxy = proxy
        self.debug_dir = Path(debug_dir)
        self.profile_dir = Path(profile_dir).resolve()
        self.driver: Optional[webdriver.Chrome] = None

    def _build_options(self) -> Options:
        opts = Options()
        self.profile_dir.mkdir(parents=True, exist_ok=True)
        opts.add_argument(f"--user-data-dir={self.profile_dir}")
        opts.add_argument("--disable-blink-features=AutomationControlled")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--lang=pt-BR")
        opts.add_argument("--window-size=1366,768")
        opts.add_experimental_option("excludeSwitches", ["enable-automation"])
        opts.add_experimental_option("useAutomationExtension", False)

        if self.headless:
            opts.add_argument("--headless=new")

        if self.proxy:
            opts.add_argument(f"--proxy-server={self.proxy}")

        return opts

    def start(self) -> None:
        if self.driver is None:
            self.driver = webdriver.Chrome(options=self._build_options())
            try:
                self.driver.execute_cdp_cmd(
                    "Page.addScriptToEvaluateOnNewDocument",
                    {
                        "source": """
                            Object.defineProperty(navigator, 'webdriver', {
                                get: () => undefined
                            });
                            Object.defineProperty(navigator, 'languages', {
                                get: () => ['pt-BR', 'pt', 'en-US', 'en']
                            });
                        """
                    },
                )
            except WebDriverException:
                pass

    def _focar_janela_principal(self) -> None:
        if self.driver is None:
            return
        try:
            handles = self.driver.window_handles
            if handles:
                self.driver.switch_to.window(handles[-1])
        except WebDriverException:
            pass

    def iniciar_sessao_autenticada(self, url_inicial: str) -> None:
        self.start()
        assert self.driver is not None
        self.driver.get(url_inicial)
        time.sleep(2.5)

        if not self.headless:
            print("\n[AÇÃO NECESSÁRIA]")
            print("1. Se houver login ou verificação de segurança no Chrome, conclua agora.")
            print("2. Aguarde a lista de resultados aparecer na tela.")
            input("3. Quando os produtos estiverem visíveis, pressione ENTER no terminal...")
            self._focar_janela_principal()

    def salvar_debug_html(self, html: str, nome: str = "pagina_debug.html") -> Path:
        self.debug_dir.mkdir(parents=True, exist_ok=True)
        destino = self.debug_dir / nome
        destino.write_text(html, encoding="utf-8")
        return destino

    @staticmethod
    def parece_bloqueio_ou_captcha(html: str) -> bool:
        soup = BeautifulSoup(html, "html.parser")
        tem_conteudo = bool(
            soup.select(
                "li.ui-search-layout__item, "
                "div.ui-search-result__wrapper, "
                "div.andes-card.poly-card, "
                "div[class*='poly-card'], "
                "h1.ui-pdp-title"
            )
        )
        if tem_conteudo:
            return False

        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        texto_visivel = soup.get_text(" ", strip=True).lower()
        sinais_visiveis = [
            "não sou um robô",
            "nao sou um robo",
            "verifica que não és um robô",
            "human verification",
            "complete a verificação",
            "suspeita de atividade incomum",
        ]
        return any(s in texto_visivel for s in sinais_visiveis)

    def aguardar_ou_tratar_bloqueio(
        self,
        html: str,
        aguardar_manual: bool = True,
        max_espera_seg: int = 120,
    ) -> bool:
        if not self.parece_bloqueio_ou_captcha(html):
            return True

        print("[AVISO] Verificação de segurança exibida pelo site.")
        if self.headless or not aguardar_manual or self.driver is None:
            return False

        self._focar_janela_principal()
        print(f"[AÇÃO] Resolva a verificação na janela do Chrome em até {max_espera_seg}s...")
        inicio = time.time()
        while (time.time() - inicio) < max_espera_seg:
            time.sleep(2.0)
            self._focar_janela_principal()
            try:
                atual = self.driver.page_source
            except WebDriverException:
                continue
            if not self.parece_bloqueio_ou_captcha(atual):
                print("[OK] Verificação concluída; retomando a coleta.")
                return True

        print("[AVISO] Tempo de espera esgotado na verificação de segurança.")
        return False

    def get_html(
        self,
        url: str,
        wait_css: str = "body",
        timeout: int = 20,
        retries: int = 3,
        scroll_completo: bool = True,
        debug_tag: Optional[str] = None,
        aguardar_manual: bool = True,
        max_espera_seg: int = 120,
        navegar: bool = True,
    ) -> Optional[str]:
        self.start()
        assert self.driver is not None
        self._focar_janela_principal()

        for attempt in range(1, retries + 1):
            try:
                if navegar:
                    self.driver.get(url)
                WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, wait_css))
                )
                time.sleep(random.uniform(1.2, 2.2))

                html = self.driver.page_source
                if not self.aguardar_ou_tratar_bloqueio(
                    html, aguardar_manual=aguardar_manual, max_espera_seg=max_espera_seg
                ):
                    if debug_tag:
                        self.salvar_debug_html(html, f"bloqueio_{debug_tag}_t{attempt}.html")
                    return None

                if scroll_completo:
                    altura = self.driver.execute_script("return document.body.scrollHeight || 1200")
                    for frac in (0.35, 0.70, 0.95):
                        self.driver.execute_script(f"window.scrollTo(0, {int(altura * frac)});")
                        time.sleep(random.uniform(0.5, 1.1))

                html_final = self.driver.page_source
                if debug_tag:
                    self.salvar_debug_html(html_final, f"{debug_tag}_t{attempt}.html")
                return html_final
            except (TimeoutException, WebDriverException) as exc:
                backoff = (2 ** attempt) + random.uniform(0.6, 1.6)
                print(f"[AVISO] Tentativa {attempt}/{retries} falhou ({url}): {exc}. Aguardando {backoff:.1f}s...")
                time.sleep(backoff)

        return None

    def expandir_avaliacoes(self, max_cliques: int = 6) -> Optional[str]:
        """Rola até a seção de opiniões (lazy-load), abre 'Ver todas as opiniões' e clica em
        'Mostrar mais' até parar de crescer. Retorna o HTML resultante (página, modal ou
        página dedicada de opiniões)."""
        if self.driver is None:
            return None
        d = self.driver
        self._focar_janela_principal()

        seletor_secao = (
            "#reviews_capability_v3, section[class*='ui-pdp-reviews'], "
            "[class*='ui-review-capability'], #reviews"
        )
        seletor_comentario = (
            "article.ui-review-capability-comments__comment, "
            "div.ui-review-capability-comments__comment, "
            "[data-testid='review-item']"
        )

        # 1) rolagem progressiva até a seção existir
        secao = None
        try:
            for _ in range(14):
                achados = d.find_elements(By.CSS_SELECTOR, seletor_secao)
                if achados:
                    secao = achados[0]
                    break
                d.execute_script("window.scrollBy(0, 700);")
                time.sleep(random.uniform(0.6, 1.0))
        except WebDriverException:
            return None
        if secao is None:
            return None

        try:
            d.execute_script("arguments[0].scrollIntoView({block:'center'});", secao)
            time.sleep(random.uniform(1.0, 1.8))
        except WebDriverException:
            pass

        # 2) 'Ver todas as opiniões'
        textos_ver_todas = (
            "Ver todas as opini", "Ver todas as avalia", "Ver todos os coment",
            "Mostrar todas as opini", "Mostrar todas as avalia", "Ver mais opini",
        )
        cond = " or ".join(f"contains(., '{t}')" for t in textos_ver_todas)
        xp_ver_todas = f"//a[{cond}] | //button[{cond}]"
        try:
            botoes = d.find_elements(By.XPATH, xp_ver_todas)
            if botoes:
                d.execute_script("arguments[0].click();", botoes[0])
                time.sleep(random.uniform(2.0, 3.2))
                self._focar_janela_principal()
        except WebDriverException:
            pass

        # 3) 'Mostrar mais' / rolagem até parar de crescer
        xp_mais = (
            "//button[contains(., 'Mostrar mais') or contains(., 'Ver mais opini') "
            "or contains(., 'Carregar mais') or contains(., 'Ver mais coment')]"
        )
        try:
            anterior = len(d.find_elements(By.CSS_SELECTOR, seletor_comentario))
            for _ in range(max_cliques):
                mais = [b for b in d.find_elements(By.XPATH, xp_mais) if b.is_displayed()]
                if mais:
                    d.execute_script("arguments[0].scrollIntoView({block:'center'});", mais[0])
                    d.execute_script("arguments[0].click();", mais[0])
                else:
                    cards = d.find_elements(By.CSS_SELECTOR, seletor_comentario)
                    if cards:
                        d.execute_script("arguments[0].scrollIntoView({block:'end'});", cards[-1])
                time.sleep(random.uniform(1.2, 2.0))
                atual = len(d.find_elements(By.CSS_SELECTOR, seletor_comentario))
                if atual <= anterior:
                    break
                anterior = atual
        except WebDriverException:
            pass

        try:
            return d.page_source
        except WebDriverException:
            return None

    def close(self) -> None:
        if self.driver is not None:
            try:
                self.driver.quit()
            except WebDriverException:
                pass
            self.driver = None


class MercadoLivreScraper:
    def __init__(self, browser: StealthBrowser):
        self.browser = browser

    @staticmethod
    def montar_url_busca(
        termo_produto: str,
        categoria: Optional[str] = None,
        subclasse: Optional[str] = None,
        pagina: int = 1,
    ) -> str:
        busca_base = termo_produto.strip() if termo_produto and termo_produto.strip() else ""
        if not busca_base:
            if subclasse and subclasse.strip().lower() != "outros":
                busca_base = subclasse.strip()
            elif categoria:
                busca_base = categoria.strip()
            else:
                busca_base = "ofertas"

        slug = re.sub(r"[^a-zA-Z0-9]+", "-", busca_base).strip("-").lower()
        slug_encoded = urllib.parse.quote(slug) if slug else urllib.parse.quote_plus(busca_base)

        if pagina <= 1:
            return f"https://lista.mercadolivre.com.br/{slug_encoded}"

        offset = ((pagina - 1) * 48) + 1
        return f"https://lista.mercadolivre.com.br/{slug_encoded}_Desde_{offset}"

    @staticmethod
    def _parse_preco(texto: Optional[str]) -> Optional[float]:
        if not texto:
            return None
        limpo_raw = re.sub(r"[^\d,\.]", "", texto.strip())
        if not limpo_raw:
            return None
        if "," in limpo_raw:
            limpo = limpo_raw.replace(".", "").replace(",", ".")
        elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+", limpo_raw):
            limpo = limpo_raw.replace(".", "")
        else:
            limpo = limpo_raw
        try:
            val = float(limpo)
            return val if val > 0 else None
        except ValueError:
            return None

    @staticmethod
    def _valor_rs(texto: Optional[str]) -> Optional[float]:
        """Extrai o 1º valor 'R$ ...' do texto, tolerando 'R$ 25 , 50' e 'R$ 1.299'."""
        if not texto:
            return None
        m = re.search(
            r"R\$\s*(\d{1,3}(?:\.\d{3})+|\d+)(?:\s*[,.]\s*(\d{2})(?!\d))?", texto
        )
        if not m:
            return None
        try:
            v = float(f"{m.group(1).replace('.', '')}.{m.group(2) or '00'}")
        except ValueError:
            return None
        return v if v > 0 else None

    @staticmethod
    def _categoria_usa_volume(categoria: Optional[str]) -> bool:
        return bool(categoria) and categoria in CATEGORIAS_COM_VOLUME

    @staticmethod
    def _extrair_moeda_e_valor_de_bloco(bloco: Optional[BeautifulSoup]) -> Optional[float]:
        if not bloco:
            return None
        frac = bloco.select_one("span.andes-money-amount__fraction")
        cents = bloco.select_one("span.andes-money-amount__cents")
        if frac:
            parte_int = frac.get_text(strip=True)
            parte_dec = cents.get_text(strip=True) if cents else ""
            comb = f"{parte_int},{parte_dec}" if parte_dec else parte_int
            return MercadoLivreScraper._parse_preco(comb)
        return MercadoLivreScraper._parse_preco(bloco.get_text(" ", strip=True))

    @staticmethod
    def _resolver_precos_e_parcelas(
        container: BeautifulSoup,
    ) -> Tuple[
        Optional[float],
        Optional[float],
        Optional[float],
        Optional[float],
        Optional[float],
        Optional[bool],
        Optional[bool],
        Optional[int],
        Optional[float],
        Optional[bool],
        Optional[str],
    ]:
        orig_el = container.select_one(
            "s.andes-money-amount, "
            "del.andes-money-amount, "
            "[class*='previous-price'] .andes-money-amount, "
            "[class*='price__original'] .andes-money-amount"
        )
        preco_original = MercadoLivreScraper._extrair_moeda_e_valor_de_bloco(orig_el)

        curr_el = container.select_one(
            "div.poly-price__current .andes-money-amount, "
            "div.ui-pdp-price__main-container .ui-pdp-price__second-line .andes-money-amount, "
            "div.ui-pdp-price__second-line .andes-money-amount, "
            ".andes-money-amount:not(s):not(del)"
        )
        preco_exibido = MercadoLivreScraper._extrair_moeda_e_valor_de_bloco(curr_el)

        preco_pix: Optional[float] = None
        preco_credito_avista: Optional[float] = None

        for el in container.select("span, p, div"):
            txt = el.get_text(" ", strip=True)
            if not txt or len(txt) > 140:
                continue
            txt_low = txt.lower()
            ruido = ("frete", "acima de", "a partir de", "compras", "cupom", "cashback", "reembolso")
            if "pix" in txt_low and preco_pix is None and not any(k in txt_low for k in ruido):
                preco_pix = MercadoLivreScraper._valor_rs(txt)
            if (
                any(
                    k in txt_low
                    for k in (
                        "crédito à vista",
                        "credito a vista",
                        "à vista no cartão",
                        "a vista no cartao",
                        "cartão à vista",
                    )
                )
                and preco_credito_avista is None
                and not any(k in txt_low for k in ruido)
            ):
                preco_credito_avista = MercadoLivreScraper._valor_rs(txt)

        # Plausibilidade: Pix/cartão à vista nunca passam muito do preço exibido.
        if preco_exibido is not None:
            if preco_pix is not None and not (0.3 * preco_exibido <= preco_pix <= preco_exibido * 1.001):
                preco_pix = None
            if preco_credito_avista is not None and not (
                0.3 * preco_exibido <= preco_credito_avista <= (preco_original or preco_exibido) * 1.001
            ):
                preco_credito_avista = None

        bloco_preco = None
        if curr_el is not None:
            bloco_preco = (
                curr_el.find_parent(
                    class_=re.compile(
                        r"poly-price__current|ui-pdp-price__second-line|ui-pdp-price__main-container"
                    )
                )
                or curr_el.parent
            )
        texto_bloco = bloco_preco.get_text(" ", strip=True).lower() if bloco_preco else ""
        preco_exibido_eh_pix: Optional[bool] = None
        preco_exibido_eh_cartao: Optional[bool] = None

        if preco_exibido is not None:
            preco_exibido_eh_pix = bool(
                (preco_pix is not None and abs(preco_exibido - preco_pix) < 0.01)
                or "pix" in texto_bloco
            )
            preco_exibido_eh_cartao = bool(
                (preco_credito_avista is not None and abs(preco_exibido - preco_credito_avista) < 0.01)
                or any(k in texto_bloco for k in ("no cartão", "no cartao", "crédito", "credito"))
            )

        parcelas_el = container.select_one(
            "span.poly-price__installments, "
            "div.poly-price__installments, "
            "p.ui-pdp-color--GREEN, "
            "span.ui-pdp-color--GREEN, "
            "[class*='installments']"
        )
        parcelas_texto_bruto: Optional[str] = None
        parcelas_qtd: Optional[int] = None
        parcela_valor: Optional[float] = None
        parcelas_sem_juros: Optional[bool] = None

        if parcelas_el:
            p_txt = re.sub(r"\s+", " ", parcelas_el.get_text(" ", strip=True))
            p_txt = re.sub(r"\s*,\s*(\d)", r",\1", p_txt)  # 'R$ 25 , 50' -> 'R$ 25,50'
            if re.search(r"\d+\s*x", p_txt, re.IGNORECASE):
                parcelas_texto_bruto = p_txt
                m_qtd = re.search(r"(\d+)\s*x", p_txt, re.IGNORECASE)
                if m_qtd:
                    parcelas_qtd = int(m_qtd.group(1))
                parcela_valor = MercadoLivreScraper._valor_rs(p_txt)
                parcelas_sem_juros = bool(re.search(r"sem juros", p_txt, re.IGNORECASE))

        # Referência = preço no cartão à vista. Nunca o preço Pix.
        preco_referencia: Optional[float] = None
        if preco_credito_avista is not None:
            preco_referencia = preco_credito_avista
        elif preco_exibido is not None:
            if preco_exibido_eh_pix:
                total_cartao = (
                    round(parcelas_qtd * parcela_valor, 2)
                    if (parcelas_sem_juros and parcelas_qtd and parcela_valor)
                    else None
                )
                if total_cartao and total_cartao > preco_exibido:
                    preco_referencia = total_cartao
                elif preco_original is not None and preco_original > preco_exibido:
                    preco_referencia = preco_original
                else:
                    preco_referencia = preco_exibido
            else:
                preco_referencia = preco_exibido

        return (
            preco_exibido,
            preco_original,
            preco_pix,
            preco_credito_avista,
            preco_referencia,
            preco_exibido_eh_pix,
            preco_exibido_eh_cartao,
            parcelas_qtd,
            parcela_valor,
            parcelas_sem_juros,
            parcelas_texto_bruto,
        )

    @staticmethod
    def _extrair_ids_e_posicao_organica(
        url: Optional[str], idx_organico_fallback: int, eh_patrocinado: bool
    ) -> Tuple[Optional[str], Optional[str], Optional[int], Optional[str]]:
        if not url:
            return None, None, None if eh_patrocinado else idx_organico_fallback, None

        url_decodificada = urllib.parse.unquote(url)
        parsed = urllib.parse.urlparse(url_decodificada)

        params: Dict[str, List[str]] = {}
        for bloco in (parsed.query, parsed.fragment):
            if bloco:
                for k, v in urllib.parse.parse_qs(bloco).items():
                    params.setdefault(k, []).extend(v)

        posicao_organica: Optional[int] = None
        if not eh_patrocinado:
            if "position" in params and params["position"]:
                m_pos = re.search(r"\d+", params["position"][0])
                if m_pos:
                    posicao_organica = int(m_pos.group(0))
            if posicao_organica is None:
                m_pos_raw = re.search(r"(?:[?&#])position=(\d+)", url_decodificada)
                posicao_organica = int(m_pos_raw.group(1)) if m_pos_raw else idx_organico_fallback

        anuncio_id: Optional[str] = None
        if "wid" in params and params["wid"]:
            m_wid = re.search(r"(MLB-?\d+)", params["wid"][0], re.IGNORECASE)
            if m_wid:
                anuncio_id = m_wid.group(1).upper().replace("-", "")
        if not anuncio_id:
            m_wid_raw = re.search(r"(?:[?&#])wid=(MLB-?\d+)", url_decodificada, re.IGNORECASE)
            if m_wid_raw:
                anuncio_id = m_wid_raw.group(1).upper().replace("-", "")

        produto_id: Optional[str] = None
        if "pdp_filters" in params:
            for filtro in params["pdp_filters"]:
                m_item = re.search(r"item_id:(MLB-?\d+)", filtro, re.IGNORECASE)
                if m_item:
                    produto_id = m_item.group(1).upper().replace("-", "")
                    break

        if not produto_id:
            m_cat = re.search(r"/p/(MLB-?\d+)", url_decodificada, re.IGNORECASE)
            if m_cat:
                produto_id = m_cat.group(1).upper().replace("-", "")

        if not produto_id and "searchVariation" in params and params["searchVariation"]:
            m_var = re.search(r"(MLB-?\d+)", params["searchVariation"][0], re.IGNORECASE)
            if m_var:
                produto_id = m_var.group(1).upper().replace("-", "")

        ids_todos = [
            m.upper().replace("-", "")
            for m in re.findall(r"(MLB-?\d{5,})", url_decodificada, re.IGNORECASE)
        ]
        if not anuncio_id and ids_todos:
            anuncio_id = ids_todos[0]
        if not produto_id and ids_todos:
            outros = [i for i in ids_todos if i != anuncio_id]
            produto_id = outros[0] if outros else ids_todos[0]

        url_limpa = url
        if "click1.mercadolivre.com.br" in url:
            for chave in ("url", "redirect", "target", "destination"):
                if chave in params and params[chave]:
                    url_limpa = urllib.parse.unquote(params[chave][0])
                    break
            if url_limpa == url:
                id_destino = anuncio_id or produto_id
                if id_destino:
                    id_hifen = re.sub(r"^(MLB)(\d+)$", r"\1-\2", id_destino)
                    url_limpa = f"https://produto.mercadolivre.com.br/{id_hifen}-_JM"

        if url_limpa and "?" in url_limpa:
            p_limpa = urllib.parse.urlparse(url_limpa)
            qs_filtrada = {
                k: v
                for k, v in urllib.parse.parse_qs(p_limpa.query).items()
                if k.lower() not in ("zip_code", "tracking_id", "sid")
            }
            nova_query = urllib.parse.urlencode(qs_filtrada, doseq=True)
            url_limpa = urllib.parse.urlunparse(p_limpa._replace(query=nova_query, fragment=""))

        return anuncio_id, produto_id, posicao_organica, url_limpa

    @staticmethod
    def _texto_e_proibido_vendedor(texto: str) -> bool:
        t = texto.strip().lower()
        if not t or len(t) > 80:
            return True
        return any(p in t for p in TEXTOS_PROIBIDOS_VENDEDOR)

    @staticmethod
    def _separar_marca_e_loja(texto_bruto: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
        if not texto_bruto:
            return None, None
        t = re.sub(r"^(vendido\s+)?por\s+", "", texto_bruto.strip(), flags=re.IGNORECASE)
        if MercadoLivreScraper._texto_e_proibido_vendedor(t):
            return None, None

        m_por = re.match(r"^(.+?)\s+por\s+(.+)$", t, re.IGNORECASE)
        if m_por:
            esq = m_por.group(1).strip()
            dir_ = m_por.group(2).strip()
            marca = (
                None
                if (esq.lower() in ("vendido", "loja oficial") or MercadoLivreScraper._texto_e_proibido_vendedor(esq))
                else esq
            )
            loja = None if MercadoLivreScraper._texto_e_proibido_vendedor(dir_) else dir_
            return marca, loja

        m_oficial = re.match(r"^loja\s+oficial\s+(.+)$", t, re.IGNORECASE)
        if m_oficial:
            nome = m_oficial.group(1).strip()
            loja = None if MercadoLivreScraper._texto_e_proibido_vendedor(t) else t
            marca = None if MercadoLivreScraper._texto_e_proibido_vendedor(nome) else nome
            return marca, loja

        return None, t

    @staticmethod
    def _extrair_volume_e_unidade(
        texto: Optional[str],
    ) -> Tuple[Optional[float], Optional[str], bool, Optional[str]]:
        if not texto:
            return None, None, False, None

        limpo = texto.lower()
        matches = list(
            re.finditer(
                r"\b(\d+(?:[.,]\d+)?)\s*(litros?|l|ml|mililitros?|kg|quilos?|g|gramas?|un(?:idades?)?)\b",
                limpo,
            )
        )
        matches = [
            m for m in matches
            if not (m.group(2) == "g" and m.group(1).replace(",", ".") in ("2.4", "5", "5.8"))
        ]
        if not matches:
            return None, None, False, None

        unidades_distintas = {
            MercadoLivreScraper._normalizar_unidade(m.group(2)) for m in matches
        }
        ambiguo = len(unidades_distintas) > 1 or len(matches) > 1
        aviso = (
            f"Múltiplas medidas/unidades detectadas em '{texto}'; usando a primeira ocorrência."
            if ambiguo
            else None
        )

        m_multi = re.search(
            r"\b(\d+)\s*(?:x|un(?:idades?)?|frascos?|gal[õo]es?)\s*(?:de\s*)?(\d+(?:[.,]\d+)?)\s*(litros?|l|ml|mililitros?|kg|quilos?|g|gramas?)\b",
            limpo,
        )
        if m_multi:
            qtd = float(m_multi.group(1))
            val = float(m_multi.group(2).replace(",", ".")) * qtd
            un = MercadoLivreScraper._normalizar_unidade(m_multi.group(3))
            return val, un, ambiguo, aviso

        primeiro = matches[0]
        val = float(primeiro.group(1).replace(",", "."))
        un = MercadoLivreScraper._normalizar_unidade(primeiro.group(2))
        return val, un, ambiguo, aviso

    @staticmethod
    def _normalizar_unidade(un_raw: str) -> str:
        u = un_raw.strip().lower()
        if u in ("l", "litro", "litros"):
            return "L"
        if u in ("ml", "mililitro", "mililitros"):
            return "ML"
        if u in ("kg", "quilo", "quilos"):
            return "KG"
        if u in ("g", "grama", "gramas"):
            return "G"
        if u in ("un", "unidade", "unidades"):
            return "UN"
        return u.upper()

    @staticmethod
    def _calcular_precos_unitarios(
        preco: Optional[float], volume_valor: Optional[float], volume_unidade: Optional[str]
    ) -> Tuple[Optional[float], Optional[float]]:
        if not preco or not volume_valor or volume_valor <= 0 or not volume_unidade:
            return None, None

        preco_por_un = round(preco / volume_valor, 2)

        if volume_unidade == "L":
            return preco_por_un, round(preco / volume_valor, 2)
        if volume_unidade == "ML":
            litros = volume_valor / 1000.0
            return preco_por_un, round(preco / litros, 2) if litros > 0 else None
        if volume_unidade == "KG":
            return preco_por_un, round(preco / volume_valor, 2)
        if volume_unidade == "G":
            quilos = volume_valor / 1000.0
            return preco_por_un, round(preco / quilos, 2) if quilos > 0 else None

        return preco_por_un, None

    @staticmethod
    def _mascarar_cep_no_texto(texto: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
        if not texto:
            return None, None
        m_cep = re.search(r"\b(\d{5})-?(\d{3})\b", texto)
        if not m_cep:
            return None, texto.strip()
        prefixo_5 = m_cep.group(1)
        texto_mascarado = re.sub(r"\b\d{5}-?\d{3}\b", f"{prefixo_5}***", texto).strip()
        return prefixo_5, texto_mascarado

    @staticmethod
    def _resolver_frete(container: BeautifulSoup) -> Tuple[Optional[bool], Optional[str], Optional[str]]:
        frete_el = container.select_one(
            "span.ui-search-item__shipping, "
            "div.poly-component__shipping, "
            "span.poly-component__shipping, "
            "div#shipping_summary p, "
            "[class*='shipping']"
        )
        txt_raw = frete_el.get_text(" ", strip=True) if frete_el else None

        if not txt_raw:
            for el in container.select("span, p, div"):
                cand = el.get_text(" ", strip=True)
                if len(cand) <= 80 and re.search(
                    r"\b(frete grátis|envio grátis|chega (hoje|amanhã)|frete)\b", cand, re.IGNORECASE
                ):
                    txt_raw = cand
                    break

        cep_5, txt_limpo = MercadoLivreScraper._mascarar_cep_no_texto(txt_raw)
        if not txt_limpo:
            return None, None, cep_5

        # remove repetições: "ou rápido sábado ou rápido sábado" -> "ou rápido sábado"
        txt_limpo = re.sub(r"\s+", " ", txt_limpo)
        txt_limpo = re.sub(
            r"(\b(?:\S+\s+){1,5}\S+)\s+\1\b", r"\1", txt_limpo, flags=re.IGNORECASE
        )
        low = txt_limpo.lower()
        if re.search(r"(acima de|a partir de)\s*r\$", low):
            return None, txt_limpo, cep_5
        if re.match(r"^gr[áa]tis\b", low) or re.search(r"\bchegar[áa]\s+gr[áa]tis\b", low):
            if "primeira compra" not in low:
                return True, txt_limpo, cep_5
        if "grátis na primeira compra" in low or "gratis na primeira compra" in low:
            return False, txt_limpo, cep_5

        if "frete grátis" in low or "envio grátis" in low:
            return True, txt_limpo, cep_5

        if "no pix" in low:
            return None, txt_limpo, cep_5

        if re.search(r"\b(chega|envio|frete)\b", low):
            return False, txt_limpo, cep_5

        return None, txt_limpo, cep_5

    @staticmethod
    def _parse_vendas_e_escopo(
        texto: Optional[str], url: Optional[str], eh_catalogo: bool = False
    ) -> Tuple[Optional[int], Optional[str], str]:
        if not texto:
            return None, None, "nao_identificado"

        m = re.search(r"(\+?\s*\d+(?:[.,]\d+)?\s*(?:mil|mi|k)?\s*vendid[oa]s?)", texto, re.IGNORECASE)
        if not m:
            return None, None, "nao_identificado"

        trecho = re.sub(r"\s+", " ", m.group(1)).strip()
        num_match = re.search(r"(\d+(?:[.,]\d+)?)", trecho)
        vendas_num: Optional[int] = None
        if num_match:
            valor = float(num_match.group(1).replace(".", "").replace(",", "."))
            if re.search(r"\d\s*(?:mil|k)\b", trecho, re.IGNORECASE):
                valor *= 1000
            elif re.search(r"\d\s*mi\b", trecho, re.IGNORECASE):
                valor *= 1_000_000
            vendas_num = int(valor)

        escopo = "catalogo_produto" if (eh_catalogo or (url and "/p/MLB" in url)) else "anuncio_individual"
        return vendas_num, trecho, escopo

    @staticmethod
    def _extrair_avaliacao_resumo(container: BeautifulSoup) -> Tuple[Optional[float], Optional[int]]:
        rating_el = container.select_one(
            "span.ui-search-reviews__rating-number, "
            "span.poly-reviews__rating, "
            "span.ui-pdp-review__rating, "
            "p.ui-review-capability__rating__average, "
            "[class*='reviews__rating'], "
            "[class*='review__rating']"
        )
        count_el = container.select_one(
            "span.ui-search-reviews__total, "
            "span.poly-reviews__total, "
            "span.ui-pdp-review__amount, "
            "p.ui-review-capability__rating__label, "
            "[class*='reviews__total'], "
            "[class*='review__amount']"
        )

        rating: Optional[float] = None
        if rating_el:
            m_r = re.search(r"(\d[.,]\d)", rating_el.get_text(strip=True))
            if m_r:
                rating = float(m_r.group(1).replace(",", "."))

        count: Optional[int] = None
        if count_el:
            digits = re.sub(r"\D", "", count_el.get_text(strip=True))
            if digits:
                count = int(digits)

        return rating, count

    def parse_resultados(
        self,
        html: str,
        execucao_id: str,
        modo_extracao: str,
        termo_produto: str,
        categoria: str,
        subclasse: str,
    ) -> List[AnuncioProduto]:
        soup = BeautifulSoup(html, "html.parser")
        anuncios: List[AnuncioProduto] = []

        cards = soup.select(
            "li.ui-search-layout__item, "
            "div.ui-search-result__wrapper, "
            "div.andes-card.poly-card, "
            "div[class*='poly-card']"
        )

        idx_organico = 0
        for card in cards:
            link_el = card.select_one(
                "a.ui-search-link, "
                "a.poly-component__title, "
                "a[href*='mercadolivre.com.br/'], "
                "a[href*='produto.mercadolivre.com.br'], "
                "a[href*='click1.mercadolivre.com.br']"
            )
            titulo_el = card.select_one(
                "h2.ui-search-item__title, "
                "h3.poly-component__title-wrapper a, "
                "a.poly-component__title, "
                ".ui-search-item__title, "
                "h2, h3"
            )

            url_raw = link_el.get("href") if link_el and link_el.has_attr("href") else None
            titulo = (titulo_el.get_text(" ", strip=True) if titulo_el else None) or (
                link_el.get_text(" ", strip=True) if link_el else None
            )
            if not titulo or not url_raw:
                continue

            eh_patrocinado = "click1.mercadolivre.com.br" in url_raw or "is_advertising=true" in url_raw
            if not eh_patrocinado:
                idx_organico += 1

            anuncio_id, produto_id, posicao_organica, url_limpa = self._extrair_ids_e_posicao_organica(
                url_raw, idx_organico_fallback=idx_organico, eh_patrocinado=eh_patrocinado
            )

            (
                preco_exibido,
                preco_original,
                preco_pix,
                preco_credito_avista,
                preco_referencia,
                exibido_eh_pix,
                exibido_eh_cartao,
                parcelas_qtd,
                parcela_valor,
                parcelas_sem_juros,
                parcelas_texto_bruto,
            ) = self._resolver_precos_e_parcelas(card)

            rating, count_reviews = self._extrair_avaliacao_resumo(card)
            frete_gratis, frete_texto, cep_5 = self._resolver_frete(card)

            vendedor_card_el = card.select_one(
                "span.poly-component__seller, "
                "p.ui-search-official-store-label, "
                "[class*='seller']"
            )
            marca_el = card.select_one("span.poly-component__brand, [class*='component__brand']")
            marca_txt = marca_el.get_text(" ", strip=True) if marca_el else None
            if marca_txt and self._texto_e_proibido_vendedor(marca_txt):
                marca_txt = None

            seller_txt = vendedor_card_el.get_text(" ", strip=True) if vendedor_card_el else None
            marca_sep, loja_sep = self._separar_marca_e_loja(seller_txt)
            marca_final = marca_txt or marca_sep

            if self._categoria_usa_volume(categoria):
                vol_val, vol_un, vol_amb, vol_aviso = self._extrair_volume_e_unidade(titulo)
            else:
                vol_val, vol_un, vol_amb, vol_aviso = None, None, False, None
            preco_por_un, preco_por_un_base = self._calcular_precos_unitarios(
                preco_referencia, vol_val, vol_un
            )

            vendas_num, vendas_txt, vendas_escopo = self._parse_vendas_e_escopo(
                card.get_text(" ", strip=True), url_limpa
            )

            atributos: Dict[str, Any] = {}
            for attr_el in card.select(
                "ul.ui-search-card-attributes__attribute-list li, "
                "li.poly-attributes-list__item"
            ):
                txt = attr_el.get_text(" ", strip=True)
                if txt and not self._texto_e_proibido_vendedor(txt):
                    atributos[f"attr_{len(atributos) + 1}"] = txt

            coletado_em = datetime.now(timezone.utc).astimezone().isoformat()

            anuncios.append(
                AnuncioProduto(
                    execucao_id=execucao_id,
                    coletado_em=coletado_em,
                    modo_extracao=modo_extracao,
                    posicao_organica=posicao_organica,
                    anuncio_id=anuncio_id,
                    produto_id=produto_id,
                    termo_produto=termo_produto,
                    categoria_selecionada=categoria,
                    subclasse_selecionada=subclasse,
                    titulo=titulo,
                    patrocinado=eh_patrocinado,
                    preco_exibido=preco_exibido,
                    preco_original=preco_original,
                    preco_pix=preco_pix,
                    preco_credito_avista=preco_credito_avista,
                    preco_referencia=preco_referencia,
                    preco_exibido_eh_pix=exibido_eh_pix,
                    preco_exibido_eh_cartao=exibido_eh_cartao,
                    parcelas_qtd=parcelas_qtd,
                    parcela_valor=parcela_valor,
                    parcelas_sem_juros=parcelas_sem_juros,
                    parcelas_texto_bruto=parcelas_texto_bruto,
                    marca=marca_final,
                    loja=loja_sep,
                    volume_valor=vol_val,
                    volume_unidade=vol_un,
                    preco_por_unidade=preco_por_un,
                    preco_por_unidade_base=preco_por_un_base,
                    volume_ambiguo=vol_amb,
                    volume_aviso=vol_aviso,
                    frete_gratis=frete_gratis,
                    frete_texto=frete_texto,
                    cep_prefixo_5=cep_5,
                    vendas_visiveis=vendas_num,
                    vendas_visiveis_texto=vendas_txt,
                    vendas_escopo=vendas_escopo,
                    avaliacao_media=rating,
                    total_avaliacoes=count_reviews,
                    url=url_limpa,
                    atributos_extra=atributos or None,
                )
            )

        return anuncios

    @staticmethod
    def _nota_do_elemento(el: Any) -> Optional[float]:
        """Nota 1-5 de um comentário: aria-label/title, texto oculto ('Avaliação 5 de 5')
        ou contagem de estrelas preenchidas."""
        if el is None:
            return None
        padroes = (
            r"(\d(?:[.,]\d)?)\s*(?:de|/)\s*5",
            r"(\d)\s*estrelas?",
        )
        candidatos: List[str] = []
        for cand in [el] + el.select("[aria-label], [title]"):
            for attr in ("aria-label", "title"):
                v = cand.get(attr) if hasattr(cand, "get") else None
                if v:
                    candidatos.append(v)
        candidatos.append(el.get_text(" ", strip=True))
        for txt in candidatos:
            for pad in padroes:
                m = re.search(pad, txt, re.IGNORECASE)
                if m:
                    nota = float(m.group(1).replace(",", "."))
                    if 0 < nota <= 5:
                        return nota
        cheias = len(
            el.select(
                "svg[class*='full'], [class*='star--full'], [class*='star--filled'], "
                "use[href*='star_full'], use[xlink\\:href*='star_full']"
            )
        )
        return float(cheias) if 0 < cheias <= 5 else None

    @staticmethod
    def _avaliacoes_json_ld(soup: BeautifulSoup) -> List[AvaliacaoItem]:
        itens: List[AvaliacaoItem] = []

        def varrer(no: Any) -> None:
            if isinstance(no, list):
                for x in no:
                    varrer(x)
            elif isinstance(no, dict):
                revs = no.get("review")
                if isinstance(revs, dict):
                    revs = [revs]
                if isinstance(revs, list):
                    for r in revs:
                        if not isinstance(r, dict):
                            continue
                        texto = (r.get("reviewBody") or r.get("description") or "").strip()
                        if len(texto) < 3:
                            continue
                        rr = r.get("reviewRating") or {}
                        try:
                            nota = float(rr.get("ratingValue")) if rr.get("ratingValue") else None
                        except (TypeError, ValueError):
                            nota = None
                        itens.append(AvaliacaoItem(texto=texto, nota=nota, data=r.get("datePublished")))
                for v in no.values():
                    if isinstance(v, (dict, list)):
                        varrer(v)

        for sc in soup.select("script[type='application/ld+json']"):
            try:
                varrer(json.loads(sc.string or sc.get_text() or ""))
            except (json.JSONDecodeError, TypeError):
                continue
        return itens

    @staticmethod
    def _extrair_avaliacoes_objeto(soup: BeautifulSoup, max_total: int = 30) -> List[Dict[str, Any]]:
        cards_rev = soup.select(
            "article.ui-review-capability-comments__comment, "
            "div.ui-review-capability-comments__comment, "
            "[data-testid='review-item'], "
            "article[class*='review-capability-comments']"
        )
        itens: List[AvaliacaoItem] = []
        vistos = set()

        for c in cards_rev:
            txt_el = c.select_one(
                "p.ui-review-capability-comments__comment__content, "
                "[data-testid='comment-content'], "
                "[class*='comment__content']"
            )
            texto = re.sub(r"\s+", " ", txt_el.get_text(" ", strip=True)) if txt_el else ""
            if len(texto) < 3 or texto in vistos:
                continue

            nota_el = c.select_one(
                "[class*='comment__rating'], [class*='rating'], "
                "[aria-label*='estrela'], [aria-label*='Avalia']"
            )
            nota = MercadoLivreScraper._nota_do_elemento(nota_el)
            if nota is None:
                m_n = re.search(r"Avalia[çc][ãa]o\s+(\d)\s+de\s+5", c.get_text(" ", strip=True), re.IGNORECASE)
                if m_n:
                    nota = float(m_n.group(1))

            data_el = c.select_one("[class*='comment__date'], time, span[class*='date']")
            data_raw = re.sub(r"\s+", " ", data_el.get_text(" ", strip=True)) if data_el else ""
            pais: Optional[str] = None
            data_str: Optional[str] = data_raw or None
            m_d = re.match(r"^(.+?)\s+(H[áa]\s.*)$", data_raw)
            if m_d:
                pais, data_str = m_d.group(1).strip(), m_d.group(2).strip()

            vistos.add(texto)
            itens.append(AvaliacaoItem(texto=texto, nota=nota, data=data_str, pais=pais))

        if not itens:
            for it in MercadoLivreScraper._avaliacoes_json_ld(soup):
                if it.texto not in vistos:
                    vistos.add(it.texto)
                    itens.append(it)

        if not itens:
            return []
        if len(itens) <= max_total:
            return [asdict(x) for x in itens]

        # metade do topo da lista (mais relevantes) + metade do final da lista
        metade = max_total // 2
        escolhidos = itens[:metade] + itens[-(max_total - metade):]
        return [asdict(x) for x in escolhidos]

    def enriquecer_anuncio(
        self,
        anuncio: AnuncioProduto,
        max_reviews: int = 30,
        aguardar_manual: bool = True,
        max_espera_seg: int = 120,
    ) -> AnuncioProduto:
        alvo_url = anuncio.url
        if not alvo_url or "click1.mercadolivre.com.br" in alvo_url:
            return anuncio

        html = self.browser.get_html(
            alvo_url,
            wait_css="body",
            timeout=15,
            retries=2,
            scroll_completo=True,
            aguardar_manual=aguardar_manual,
            max_espera_seg=max_espera_seg,
            navegar=True,
        )
        if not html:
            return anuncio

        soup = BeautifulSoup(html, "html.parser")
        eh_catalogo = bool(
            soup.select_one("[class*='catalog'], [data-testid='catalog-badge']")
            or "/p/MLB" in alvo_url
        )

        subtitulo_el = soup.select_one("span.ui-pdp-subtitle")
        if subtitulo_el:
            sub_txt = subtitulo_el.get_text(" ", strip=True)
            partes_sub = [p.strip() for p in sub_txt.split("|")]
            if partes_sub and not anuncio.condicao:
                anuncio.condicao = partes_sub[0]
            vendas_num, vendas_txt, escopo = self._parse_vendas_e_escopo(
                sub_txt, alvo_url, eh_catalogo=eh_catalogo
            )
            if vendas_num is not None or vendas_txt is not None:
                anuncio.vendas_visiveis = vendas_num
                anuncio.vendas_visiveis_texto = vendas_txt
                anuncio.vendas_escopo = escopo

        (
            p_exib,
            p_orig,
            p_pix,
            p_cred,
            p_ref,
            ex_pix,
            ex_cart,
            parc_qtd,
            parc_val,
            parc_sj,
            parc_txt,
        ) = self._resolver_precos_e_parcelas(soup)

        if p_exib is not None and anuncio.preco_exibido is None:
            anuncio.preco_exibido = p_exib
        if p_orig is not None:
            anuncio.preco_original = p_orig
        if p_pix is not None:
            anuncio.preco_pix = p_pix
        if p_cred is not None:
            anuncio.preco_credito_avista = p_cred
        if p_ref is not None:
            anuncio.preco_referencia = p_ref
        if ex_pix is not None:
            anuncio.preco_exibido_eh_pix = ex_pix
        if ex_cart is not None:
            anuncio.preco_exibido_eh_cartao = ex_cart
        if parc_qtd is not None:
            anuncio.parcelas_qtd = parc_qtd
        if parc_val is not None:
            anuncio.parcela_valor = parc_val
        if parc_sj is not None:
            anuncio.parcelas_sem_juros = parc_sj
        if parc_txt is not None:
            anuncio.parcelas_texto_bruto = parc_txt

        vendedor_el = soup.select_one(
            "a.ui-pdp-media__action, "
            "span.ui-pdp-seller__header-title, "
            "div.ui-seller-info__title, "
            "button[data-testid='seller-info-button'], "
            "p.ui-pdp-seller__header__title, "
            "div.ui-pdp-seller__header__title, "
            "h2[class*='seller'], [class*='seller-info'] h2, [class*='seller_info'] h2, "
            "a[href*='/pagina/'], a[href*='/loja/']"
        )
        if vendedor_el is None:
            m_v = re.search(
                r"Vendido por\s+(.{2,60}?)(?=\s+(?:MercadoL[íi]der|Loja oficial|\d|\+|Ver mais)|$)",
                soup.get_text(" ", strip=True),
            )
            if m_v:
                vendedor_el = BeautifulSoup(f"<span>{m_v.group(1)}</span>", "html.parser").span
        if vendedor_el:
            v_txt = re.sub(r"^Vendido por\s*", "", vendedor_el.get_text(" ", strip=True), flags=re.IGNORECASE).strip()
            marca_sep, loja_sep = self._separar_marca_e_loja(v_txt)
            if loja_sep:
                anuncio.loja = loja_sep
            if not anuncio.marca and marca_sep:
                anuncio.marca = marca_sep

        rat_pdp, cnt_pdp = self._extrair_avaliacao_resumo(soup)
        if rat_pdp is not None:
            anuncio.avaliacao_media = rat_pdp
        if cnt_pdp is not None:
            anuncio.total_avaliacoes = cnt_pdp

        perguntas_els = soup.select(
            "div.ui-pdp-qadb__questions-list__question, "
            "span.ui-pdp-qadb__questions-list__question__label, "
            "[data-testid='question-item']"
        )
        if perguntas_els:
            anuncio.total_perguntas = len(perguntas_els)
        else:
            q_link = soup.select_one("a[href*='questions'], button[data-testid='see-all-questions']")
            if q_link:
                m_q = re.search(r"(\d+)", q_link.get_text(" ", strip=True))
                if m_q:
                    anuncio.total_perguntas = int(m_q.group(1))

        frete_gratis_pdp, frete_txt_pdp, cep_5_pdp = self._resolver_frete(soup)
        if frete_txt_pdp:
            anuncio.frete_texto = frete_txt_pdp
            anuncio.frete_gratis = frete_gratis_pdp
        if cep_5_pdp:
            anuncio.cep_prefixo_5 = cep_5_pdp

        ficha = anuncio.atributos_extra.copy() if anuncio.atributos_extra else {}
        for row in soup.select("table.andes-table tr, div.ui-vpp-striped-specs__row"):
            cols = [c.get_text(" ", strip=True) for c in row.select("th, td, div")]
            if len(cols) >= 2 and cols[0] and cols[1] and cols[0] != cols[1]:
                chave_spec, valor_spec = cols[0], cols[1]
                if self._texto_e_proibido_vendedor(chave_spec) and self._texto_e_proibido_vendedor(valor_spec):
                    continue
                ficha[chave_spec] = valor_spec

                chave_low = chave_spec.lower()
                if not anuncio.marca and chave_low == "marca" and not self._texto_e_proibido_vendedor(valor_spec):
                    anuncio.marca = valor_spec

                if self._categoria_usa_volume(anuncio.categoria_selecionada) and (
                    anuncio.volume_valor is None or anuncio.volume_unidade is None
                ) and any(
                    k in chave_low
                    for k in ("volume", "conteúdo", "conteudo", "peso líquido", "capacidade", "unidades por kit")
                ):
                    v_val, v_un, v_amb, v_aviso = self._extrair_volume_e_unidade(valor_spec)
                    if v_val is not None:
                        anuncio.volume_valor = v_val
                        anuncio.volume_unidade = v_un
                        anuncio.volume_ambiguo = v_amb
                        anuncio.volume_aviso = v_aviso

        preco_base_calc = anuncio.preco_referencia or anuncio.preco_exibido
        p_un, p_un_base = self._calcular_precos_unitarios(
            preco_base_calc, anuncio.volume_valor, anuncio.volume_unidade
        )
        anuncio.preco_por_unidade = p_un
        anuncio.preco_por_unidade_base = p_un_base
        anuncio.atributos_extra = ficha or None

        # Avaliações: por último, pois a expansão pode navegar/abrir modal e alterar a página.
        avaliacoes_obj = self._extrair_avaliacoes_objeto(soup, max_total=max_reviews)
        if len(avaliacoes_obj) < max_reviews:
            html_rev = self.browser.expandir_avaliacoes()
            if html_rev:
                soup_rev = BeautifulSoup(html_rev, "html.parser")
                mais = self._extrair_avaliacoes_objeto(soup_rev, max_total=max_reviews)
                if len(mais) > len(avaliacoes_obj):
                    avaliacoes_obj = mais
        if avaliacoes_obj:
            anuncio.avaliacoes_detalhadas = avaliacoes_obj
        elif (anuncio.total_avaliacoes or 0) > 0:
            self.browser.salvar_debug_html(
                html, f"sem_reviews_{anuncio.anuncio_id or anuncio.produto_id}.html"
            )
            print(
                f"[AVISO] {anuncio.anuncio_id or anuncio.produto_id}: "
                f"{anuncio.total_avaliacoes} avaliações no resumo, mas nenhum comentário extraído."
            )

        anuncio.coletado_em = datetime.now(timezone.utc).astimezone().isoformat()
        return anuncio

    @staticmethod
    def validar_registro(item: AnuncioProduto) -> Tuple[bool, List[str]]:
        avisos: List[str] = []
        if not item.anuncio_id and not item.produto_id:
            return False, ["Sem anuncio_id e sem produto_id"]
        if not item.titulo or len(item.titulo.strip()) < 3:
            return False, ["Título ausente ou inválido"]
        if item.preco_referencia is None or item.preco_referencia <= 0:
            return False, ["preco_referencia ausente ou <= 0"]

        if item.preco_pix is not None and item.preco_referencia == item.preco_pix:
            return False, ["Violação de regra: preco_referencia igual ao preco_pix"]

        if item.volume_ambiguo and item.volume_aviso:
            avisos.append(item.volume_aviso)
        if item.marca and MercadoLivreScraper._texto_e_proibido_vendedor(item.marca):
            avisos.append(f"Marca suspeita filtrada: {item.marca}")
        if item.loja and MercadoLivreScraper._texto_e_proibido_vendedor(item.loja):
            avisos.append(f"Loja suspeita filtrada: {item.loja}")

        return True, avisos

    def _construir_alvos_extracao(
        self,
        modo_extracao: str,
        categoria: str,
        subclasse: str,
        termo_produto: str,
    ) -> List[Tuple[str, str]]:
        """Retorna lista de pares (subclasse_alvo, termo_busca) conforme o modo."""
        termo_limpo = termo_produto.strip() if termo_produto else ""
        if modo_extracao == "geral":
            subclasses = CATEGORIAS_ML.get(categoria, [subclasse])
            alvos: List[Tuple[str, str]] = []
            for sub in subclasses:
                if termo_limpo:
                    alvos.append((sub, f"{sub} {termo_limpo}".strip()))
                else:
                    alvos.append((sub, "" if sub.lower() == "outros" else sub))
            return alvos

        # Modo padrão: por_categoria
        return [(subclasse, termo_limpo)]

    def coletar_amostra(
        self,
        categoria: str,
        subclasse: str,
        termo_produto: str = "",
        modo_extracao: str = "por_categoria",
        tamanho_amostra: int = 800,
        max_paginas: int = 5,
        min_comparaveis: int = 10,
        enriquecer_top_n_organicos: int = 40,
        salvar_debug_se_vazio: bool = True,
        aguardar_manual: bool = True,
        max_espera_seg: int = 120,
    ) -> Tuple[List[AnuncioProduto], Dict[str, Any]]:
        modo_norm = modo_extracao if modo_extracao in ("por_categoria", "geral") else "por_categoria"
        execucao_id = uuid.uuid4().hex[:12]
        coletados: List[AnuncioProduto] = []
        chaves_vistas = set()
        linhas_rejeitadas = 0
        avisos_execucao: List[str] = []

        alvos = self._construir_alvos_extracao(modo_norm, categoria, subclasse, termo_produto)
        print(
            f"[EXECUÇÃO] ID: {execucao_id} | Modo: {modo_norm} | "
            f"Categoria: {categoria} | Alvos: {len(alvos)}"
        )

        primeira_sub, primeiro_termo = alvos[0]
        url_primeira = self.montar_url_busca(
            termo_produto=primeiro_termo,
            categoria=categoria,
            subclasse=primeira_sub,
            pagina=1,
        )
        if aguardar_manual:
            self.browser.iniciar_sessao_autenticada(url_primeira)

        primeira_requisicao = True
        for sub_alvo, termo_alvo in alvos:
            if len(coletados) >= tamanho_amostra:
                break

            termo_rotulo = termo_alvo if termo_alvo else (sub_alvo if sub_alvo.lower() != "outros" else categoria)
            print(f"\n[ALVO] Subclasse: '{sub_alvo}' | Recorte: '{termo_rotulo}'")

            for pagina in range(1, max_paginas + 1):
                if len(coletados) >= tamanho_amostra:
                    break

                url = self.montar_url_busca(
                    termo_produto=termo_alvo,
                    categoria=categoria,
                    subclasse=sub_alvo,
                    pagina=pagina,
                )
                print(
                    f"[1ª PASSADA] [{modo_norm}] {sub_alvo} | Pág {pagina}/{max_paginas} | "
                    f"Coletados: {len(coletados)}/{tamanho_amostra}"
                )

                ja_na_tela_inicial = primeira_requisicao and aguardar_manual and not self.browser.headless
                debug_tag = f"p{pagina}" if (salvar_debug_se_vazio and primeira_requisicao) else None

                html = self.browser.get_html(
                    url,
                    debug_tag=debug_tag,
                    aguardar_manual=aguardar_manual,
                    max_espera_seg=max_espera_seg,
                    navegar=not ja_na_tela_inicial,
                )
                primeira_requisicao = False

                if not html:
                    print(f"[AVISO] Sem HTML liberado na página {pagina} ({sub_alvo}); avançando.")
                    break

                itens_pagina = self.parse_resultados(
                    html=html,
                    execucao_id=execucao_id,
                    modo_extracao=modo_norm,
                    termo_produto=termo_rotulo,
                    categoria=categoria,
                    subclasse=sub_alvo,
                )
                print(f"[INFO] {len(itens_pagina)} anúncios parseados na página {pagina}.")

                if not itens_pagina:
                    if salvar_debug_se_vazio:
                        caminho = self.browser.salvar_debug_html(html, f"vazio_{sub_alvo[:15]}_p{pagina}.html")
                        print(f"[DEBUG] 0 itens parseados. HTML salvo em: {caminho}")
                    break

                novos_na_pagina = 0
                for item in itens_pagina:
                    if len(coletados) >= tamanho_amostra:
                        break
                    valido, motivos_ou_avisos = self.validar_registro(item)
                    if not valido:
                        linhas_rejeitadas += 1
                        avisos_execucao.append(f"Item rejeitado ({item.titulo}): {motivos_ou_avisos}")
                        continue

                    avisos_execucao.extend(motivos_ou_avisos)
                    chave = item.anuncio_id or item.produto_id or item.url
                    if chave and chave not in chaves_vistas:
                        chaves_vistas.add(chave)
                        coletados.append(item)
                        novos_na_pagina += 1

                if novos_na_pagina == 0:
                    print("[INFO] Nenhum anúncio inédito nesta página; avançando.")
                    break

                time.sleep(random.uniform(3.5, 7.0))

        organicos_indices = [
            i for i, item in enumerate(coletados) if not item.patrocinado
        ][:enriquecer_top_n_organicos]

        print(f"\n[2ª PASSADA] Visitando {len(organicos_indices)} anúncios orgânicos na PDP...")
        for ordem, idx in enumerate(organicos_indices, start=1):
            item = coletados[idx]
            print(
                f"  -> ({ordem}/{len(organicos_indices)}) [Org #{item.posicao_organica}] "
                f"{item.anuncio_id or item.produto_id} | {(item.titulo or '')[:50]}..."
            )
            enriquecido = self.enriquecer_anuncio(
                item,
                max_reviews=30,
                aguardar_manual=aguardar_manual,
                max_espera_seg=max_espera_seg,
            )
            valido, motivos_ou_avisos = self.validar_registro(enriquecido)
            if valido:
                coletados[idx] = enriquecido
                avisos_execucao.extend(motivos_ou_avisos)
            else:
                linhas_rejeitadas += 1
                avisos_execucao.append(f"Rejeitado pós-PDP ({item.anuncio_id}): {motivos_ou_avisos}")
            time.sleep(random.uniform(2.5, 5.5))

        comparaveis = sum(
            1 for x in coletados if x.preco_por_unidade_base is not None or x.preco_por_unidade is not None
        )
        com_comentarios = sum(1 for x in coletados if x.avaliacoes_detalhadas)
        relatorio = {
            "execucao_id": execucao_id,
            "modo_extracao": modo_norm,
            "termo_produto": termo_produto,
            "categoria": categoria,
            "subclasse": subclasse,
            "alvos_percorridos": len(alvos),
            "total_validos": len(coletados),
            "linhas_rejeitadas": linhas_rejeitadas,
            "comparaveis_com_preco_unitario": comparaveis,
            "atingiu_minimo_comparaveis": comparaveis >= min_comparaveis,
            "organicos_enriquecidos_pdp": len(organicos_indices),
            "anuncios_com_comentarios": com_comentarios,
            "total_avisos": len(avisos_execucao),
            "avisos": avisos_execucao[:25],
        }
        return coletados, relatorio


def salvar_resultados(
    anuncios: Iterable[AnuncioProduto],
    relatorio: Dict[str, Any],
    caminho_base: str = "amostra_ml",
) -> None:
    lista = list(anuncios)
    jsonl_path = Path(f"{caminho_base}.jsonl")
    csv_path = Path(f"{caminho_base}.csv")
    rel_path = Path(f"{caminho_base}_relatorio.json")

    with jsonl_path.open("w", encoding="utf-8") as f_json:
        for item in lista:
            f_json.write(json.dumps(asdict(item), ensure_ascii=False) + "\n")

    campos = [
        "execucao_id",
        "coletado_em",
        "modo_extracao",
        "posicao_organica",
        "anuncio_id",
        "produto_id",
        "termo_produto",
        "categoria_selecionada",
        "subclasse_selecionada",
        "titulo",
        "moeda",
        "patrocinado",
        "condicao",
        "preco_exibido",
        "preco_original",
        "preco_pix",
        "preco_credito_avista",
        "preco_referencia",
        "preco_exibido_eh_pix",
        "preco_exibido_eh_cartao",
        "parcelas_qtd",
        "parcela_valor",
        "parcelas_sem_juros",
        "parcelas_texto_bruto",
        "marca",
        "loja",
        "volume_valor",
        "volume_unidade",
        "preco_por_unidade",
        "preco_por_unidade_base",
        "volume_ambiguo",
        "volume_aviso",
        "frete_gratis",
        "frete_texto",
        "cep_prefixo_5",
        "vendas_visiveis",
        "vendas_visiveis_texto",
        "vendas_escopo",
        "avaliacao_media",
        "total_avaliacoes",
        "total_perguntas",
        "avaliacoes_detalhadas",
        "url",
        "atributos_extra",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f_csv:
        writer = csv.DictWriter(f_csv, fieldnames=campos, extrasaction="ignore")
        writer.writeheader()
        for item in lista:
            linha = asdict(item)
            linha["avaliacoes_detalhadas"] = (
                json.dumps(linha["avaliacoes_detalhadas"], ensure_ascii=False)
                if linha["avaliacoes_detalhadas"]
                else ""
            )
            linha["atributos_extra"] = (
                json.dumps(linha["atributos_extra"], ensure_ascii=False)
                if linha["atributos_extra"]
                else ""
            )
            writer.writerow(linha)

    rel_path.write_text(json.dumps(relatorio, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n[OK] {len(lista)} registros salvos em '{jsonl_path}' e '{csv_path}'.")
    print(f"[RELATÓRIO] Salvo em '{rel_path}': {json.dumps(relatorio, ensure_ascii=False)}")


def executar_teste_aceite_30(registros: List[AnuncioProduto]) -> Dict[str, Any]:
    lote = registros[:30]
    falhas: List[Dict[str, Any]] = []
    for idx, r in enumerate(lote, start=1):
        erros_item: List[str] = []
        if not r.anuncio_id and not r.produto_id:
            erros_item.append("sem_id")
        if not r.coletado_em or not r.execucao_id:
            erros_item.append("sem_rastreabilidade")
        if r.preco_referencia is None:
            erros_item.append("sem_preco_referencia")
        if r.preco_pix is not None and r.preco_referencia == r.preco_pix:
            erros_item.append("preco_referencia_igual_pix")
        if r.frete_texto and re.search(r"\b\d{5}-?\d{3}\b", r.frete_texto):
            erros_item.append("cep_nao_mascarado_em_frete_texto")
        if r.marca and MercadoLivreScraper._texto_e_proibido_vendedor(r.marca):
            erros_item.append("marca_proibida")
        if r.loja and MercadoLivreScraper._texto_e_proibido_vendedor(r.loja):
            erros_item.append("loja_proibida")
        if len(r.avaliacoes_detalhadas) > 30:
            erros_item.append("excesso_avaliacoes_gt_30")

        if erros_item:
            falhas.append({"linha": idx, "anuncio_id": r.anuncio_id, "erros": erros_item})

    return {
        "total_avaliados": len(lote),
        "aprovados": len(lote) - len(falhas),
        "reprovados": len(falhas),
        "taxa_aprovacao": round(((len(lote) - len(falhas)) / len(lote)) * 100, 2) if lote else 0.0,
        "falhas": falhas,
    }


def _escolher_da_lista(titulo: str, opcoes: List[str]) -> str:
    print(f"\n=== {titulo} ===")
    for idx, item in enumerate(opcoes, start=1):
        print(f"  {idx:2d}. {item}")

    while True:
        escolha = input(f"Digite o número (1-{len(opcoes)}) ou parte do nome: ").strip()
        if escolha.isdigit():
            pos = int(escolha)
            if 1 <= pos <= len(opcoes):
                return opcoes[pos - 1]
        elif escolha:
            matches = [o for o in opcoes if escolha.lower() in o.lower()]
            if len(matches) == 1:
                return matches[0]
            if len(matches) > 1:
                print("Várias opções encontradas:")
                for m in matches:
                    print(f"  - {m}")
        print("[AVISO] Seleção inválida. Tente novamente.")


def interface_interativa() -> Tuple[str, str, str, str, int, int, int, bool]:
    modo_extracao = _escolher_da_lista(
        "Selecione o Tipo de Extração",
        ["por_categoria", "geral"],
    )

    categorias = list(CATEGORIAS_ML.keys())
    categoria = _escolher_da_lista("Selecione a Categoria", categorias)

    if modo_extracao == "por_categoria":
        subclasse = _escolher_da_lista(f"Selecione a Subclasse ({categoria})", CATEGORIAS_ML[categoria])
        termo_produto = input(
            "\nRecorte / termo do produto buscado (opcional; Enter para visão geral da subclasse): "
        ).strip()
    else:
        subclasse = CATEGORIAS_ML[categoria][0]
        termo_produto = input(
            "\nFiltro/termo adicional para visão geral da categoria (opcional; Enter para varrer toda a categoria): "
        ).strip()

    amostra_str = input("Tamanho da amostra desejada [padrão: 800]: ").strip()
    tamanho_amostra = int(amostra_str) if amostra_str.isdigit() and int(amostra_str) > 0 else 800

    pags_str = input("Máximo de páginas por alvo [padrão: 5]: ").strip()
    max_paginas = int(pags_str) if pags_str.isdigit() and int(pags_str) > 0 else 5

    pdp_str = input("Quantos anúncios orgânicos visitar na 2ª passada (PDP)? [padrão: 40]: ").strip()
    enriquecer_top_n = int(pdp_str) if pdp_str.isdigit() and int(pdp_str) >= 0 else 40

    headless_str = input("Rodar Chrome em modo headless? (s/N) [padrão: N]: ").strip().lower()
    headless = headless_str in ("s", "sim", "y", "yes")

    return (
        modo_extracao,
        categoria,
        subclasse,
        termo_produto,
        tamanho_amostra,
        max_paginas,
        enriquecer_top_n,
        headless,
    )


if __name__ == "__main__":
    (
        modo_sel,
        categoria_sel,
        subclasse_sel,
        termo_sel,
        amostra_alvo,
        max_pags,
        top_n_pdp,
        modo_headless,
    ) = interface_interativa()

    browser = StealthBrowser(headless=modo_headless)
    try:
        scraper = MercadoLivreScraper(browser)
        dados, relatorio_exec = scraper.coletar_amostra(
            categoria=categoria_sel,
            subclasse=subclasse_sel,
            termo_produto=termo_sel,
            modo_extracao=modo_sel,
            tamanho_amostra=amostra_alvo,
            max_paginas=max_pags,
            min_comparaveis=10,
            enriquecer_top_n_organicos=top_n_pdp,
            aguardar_manual=not modo_headless,
            max_espera_seg=120,
        )
        slug_arq = re.sub(
            r"[^a-zA-Z0-9]+", "_", f"{modo_sel}_{categoria_sel}_{subclasse_sel}_{termo_sel}"
        ).strip("_").lower()
        salvar_resultados(dados, relatorio_exec, caminho_base=f"ml_{slug_arq[:60]}")

        aceite = executar_teste_aceite_30(dados)
        print(f"[TESTE DE ACEITE 30] {json.dumps(aceite, ensure_ascii=False)}")
    finally:
        browser.close()
