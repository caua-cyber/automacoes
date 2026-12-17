# -*- coding: utf-8 -*-
"""Gera plano.html (Plano de Negócios GrowData v3). Depois: node render.js -> GrowData_Plano_de_Negocios_v3.pdf"""

MESES = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
CLIENTES = [1, 3, 4, 6, 8, 10, 12, 14, 16, 17, 18, 19]
MENSAL, IMPLANT, IMPOSTO, FERRAMENTA = 297, 500, 0.06, 30


def brl(v):
    return 'R$ ' + f'{v:,.0f}'.replace(',', '.')


def projecao():
    linhas, ant, acum = [], 0, 0
    for i, m in enumerate(MESES):
        c = CLIENTES[i]
        novos = c - ant
        ant = c
        mrr = c * MENSAL
        imp = novos * IMPLANT
        rec = mrr + imp
        tax = round(rec * IMPOSTO)
        ferr = FERRAMENTA * c
        fixo = 100 if i == 0 else 300
        res = rec - tax - ferr - fixo
        acum += res
        linhas.append(dict(m=m, c=c, novos=novos, mrr=mrr, imp=imp, rec=rec, tax=tax, ferr=ferr, fixo=fixo, res=res, acum=acum))
    return linhas


P = projecao()


def tabela_fin():
    h = ['<table class="fin"><thead><tr><th>2027</th><th>Clientes</th><th>Novos</th><th>Mensalidades</th>'
         '<th>Implantações</th><th>Receita</th><th>Imposto 6%</th><th>Ferramentas</th><th>Fixos</th>'
         '<th>Resultado</th><th>Acumulado</th></tr></thead><tbody>']
    for l in P:
        cls = ' class="hit"' if l['mrr'] >= 4500 else ''
        h.append(f'<tr{cls}><td>{l["m"]}</td><td class="n">{l["c"]}</td><td class="n">{l["novos"]}</td>'
                 f'<td class="n">{brl(l["mrr"])}</td><td class="n">{brl(l["imp"])}</td><td class="n b">{brl(l["rec"])}</td>'
                 f'<td class="n">{brl(l["tax"])}</td><td class="n">{brl(l["ferr"])}</td><td class="n">{brl(l["fixo"])}</td>'
                 f'<td class="n b">{brl(l["res"])}</td><td class="n">{brl(l["acum"])}</td></tr>')
    tot = sum(l['rec'] for l in P)
    totr = sum(l['res'] for l in P)
    h.append(f'<tr class="tot"><td>Ano</td><td></td><td class="n">{sum(l["novos"] for l in P)}</td>'
             f'<td class="n">{brl(sum(l["mrr"] for l in P))}</td><td class="n">{brl(sum(l["imp"] for l in P))}</td>'
             f'<td class="n">{brl(tot)}</td><td class="n">{brl(sum(l["tax"] for l in P))}</td>'
             f'<td class="n">{brl(sum(l["ferr"] for l in P))}</td><td class="n">{brl(sum(l["fixo"] for l in P))}</td>'
             f'<td class="n">{brl(totr)}</td><td></td></tr>')
    h.append('</tbody></table>')
    return ''.join(h)


def grafico_mrr():
    W, H = 660, 250
    x0, y0, y1 = 56, 24, 200  # área do gráfico: y0 topo, y1 base
    vmax = 6000
    bw = 34
    passo = (W - x0 - 16) / 12
    Y = lambda v: y1 - (v / vmax) * (y1 - y0)
    s = [f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Receita recorrente por mês em 2027">']
    for v in range(0, vmax + 1, 1500):
        s.append(f'<line x1="{x0}" x2="{W-16}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#E3E7EC" stroke-width="1"/>')
        s.append(f'<text x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end" class="ax">{brl(v)}</text>')
    for i, l in enumerate(P):
        cx = x0 + passo * i + passo / 2
        hit = l['mrr'] >= 4500
        cor = '#19C37D' if hit else '#0B1F3A'
        s.append(f'<rect x="{cx-bw/2:.1f}" y="{Y(l["mrr"]):.1f}" width="{bw}" height="{y1-Y(l["mrr"]):.1f}" rx="3" fill="{cor}"/>')
        s.append(f'<text x="{cx:.1f}" y="{y1+16}" text-anchor="middle" class="ax">{l["m"]}</text>')
        rot = f'{l["mrr"]/1000:.1f}'.replace('.', ',') + ' mil'
        s.append(f'<text x="{cx:.1f}" y="{Y(l["mrr"])-6:.1f}" text-anchor="middle" class="val">{rot}</text>')
    s.append(f'<line x1="{x0}" x2="{W-16}" y1="{Y(4500):.1f}" y2="{Y(4500):.1f}" stroke="#F5A524" stroke-width="2" stroke-dasharray="6 4"/>')
    s.append(f'<text x="{x0+6}" y="{Y(4500)-8:.1f}" class="lbl" fill="#B7791F">Meta de saída: R$ 4.500 por mês, 3 meses seguidos</text>')
    s.append(f'<text x="{x0}" y="{H-6}" class="ax">Verde: meses que contam para a saída do emprego (set, out, nov). Saída planejada: dezembro de 2027.</text>')
    s.append('</svg>')
    return ''.join(s)


def grafico_funil():
    etapas = [('Negócios listados no Google Maps', 100), ('Visitas feitas', 40), ('Diagnósticos mostrados', 15),
              ('Propostas apresentadas', 6), ('Clientes fechados', 2)]
    W = 660
    s = [f'<svg viewBox="0 0 {W} 250" class="chart" role="img" aria-label="Funil de vendas do sprint">']
    for i, (nome, n) in enumerate(etapas):
        y = 10 + i * 46
        w = max(28, 420 * n / 100)
        x = 20
        cor = '#19C37D' if i == len(etapas) - 1 else '#0B1F3A'
        op = 1 if i in (0, len(etapas) - 1) else 0.85 - i * 0.12
        s.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="4" fill="{cor}" fill-opacity="{op:.2f}"/>')
        s.append(f'<text x="{x + w + 12:.0f}" y="{y+22}" class="fnum">{n}</text>')
        s.append(f'<text x="{x + w + 56:.0f}" y="{y+22}" class="flab">{nome}</text>')
        if i > 0:
            taxa = round(100 * n / etapas[i - 1][1])
            s.append(f'<text x="{W-10}" y="{y+22}" text-anchor="end" class="ax">{taxa}% da etapa anterior</text>')
    s.append('</svg>')
    return ''.join(s)


LOGO = ('<svg viewBox="0 0 64 64" class="logo-mark" aria-hidden="true">'
        '<rect x="6" y="34" width="12" height="22" rx="3" fill="currentColor" opacity=".55"/>'
        '<rect x="26" y="22" width="12" height="34" rx="3" fill="currentColor" opacity=".8"/>'
        '<rect x="46" y="8" width="12" height="48" rx="3" fill="#19C37D"/></svg>')

ESTAGIOS = [
    ('9', 'Prova', '17/12/2026 a 13/01/2027', 'Sprint das férias: diagnósticos, 1 caso gratuito, primeiras vendas',
     '1 implantação paga e 1 mensalidade', 'Fundador sozinho', True),
    ('8', 'Primeiros casos', 'jan a abr/2027', 'Clientes de Volta vendido sempre com o mesmo roteiro; casos com números',
     '6 clientes, R$ 1.800/mês e a 1ª indicação', 'Fundador sozinho', False),
    ('7', 'Máquina de entrega', 'mai a nov/2027', 'Lista de sumidas, mensagens e relatório automáticos; até 1,5 h por cliente',
     '16+ clientes e R$ 4.500/mês por 3 meses: saída do emprego', 'Fundador sozinho', False),
    ('6', 'Canais e primeiro ajudante', 'dez/2027 a jun/2028', 'Contadores, distribuidoras de cosméticos e sistemas de agenda como canais',
     '35 clientes e R$ 10 mil/mês', 'Freelancer de suporte por cliente', False),
    ('5', 'Produto', 'jul/2028 a dez/2028', 'Software Clientes de Volta: o dono conecta a agenda e o sistema faz o resto',
     '200 assinantes e R$ 30 mil/mês', '1 dev + 1 sucesso do cliente', False),
    ('4', 'Novos nichos', '2029', 'O mesmo motor para odontologia, pet shops, academias; varejo com estoque',
     '1.000 clientes e R$ 150 mil/mês', 'Time de 8 a 12; rodada seed opcional', False),
    ('3', 'Dados como ativo', '2030', 'Índice de retenção por segmento e região; a tese de marketplace volta aqui',
     '2ª linha de receita vinda de dados', 'Time de dados', False),
    ('2', 'Serviços financeiros', '2031 e 2032', 'Com parceiros: crédito e antecipação com base na receita recorrente',
     'Receita financeira com inadimplência sob controle', 'Parcerias reguladas', False),
    ('1', 'América Latina', '2033 e 2034', 'México, Colômbia e Chile com o produto validado no Brasil',
     'Operação lucrativa em 2 países', 'Times locais', False),
    ('0', 'Império GrowData', '2035', 'A plataforma de crescimento por recompra dos pequenos negócios da América Latina',
     'O objetivo final', '—', False),
]


def roadmap():
    h = ['<div class="road">']
    for n, nome, per, obj, port, gente, atual in ESTAGIOS:
        h.append(f'<div class="stage{" now" if atual else ""}"><div class="sn">{n}</div><div class="sb">'
                 f'<div class="st"><span class="sname">{nome}</span><span class="sper">{per}{" · você está aqui" if atual else ""}</span></div>'
                 f'<div class="sobj">{obj}</div><div class="sgate"><b>Portão:</b> {port}</div></div></div>')
    h.append('</div>')
    return ''.join(h)


def tabela_estagios():
    h = ['<table><thead><tr><th>Estágio</th><th>Período</th><th>Objetivo</th><th>Portão para avançar</th><th>Pessoas</th></tr></thead><tbody>']
    for n, nome, per, obj, port, gente, _ in ESTAGIOS:
        h.append(f'<tr><td><b class="mono">{n}</b> · {nome}</td><td>{per}</td><td>{obj}</td><td>{port}</td><td>{gente}</td></tr>')
    h.append('</tbody></table>')
    return ''.join(h)


with open('plano_template.html', encoding='utf-8') as f:
    html = f.read()

ult = P[-1]
html = (html.replace('{{TABELA_FIN}}', tabela_fin())
        .replace('{{GRAFICO_MRR}}', grafico_mrr())
        .replace('{{GRAFICO_FUNIL}}', grafico_funil())
        .replace('{{ROADMAP}}', roadmap())
        .replace('{{TABELA_ESTAGIOS}}', tabela_estagios())
        .replace('{{LOGO}}', LOGO)
        .replace('{{REC_ANO}}', brl(sum(l['rec'] for l in P)))
        .replace('{{RES_ANO}}', brl(sum(l['res'] for l in P)))
        .replace('{{MRR_DEZ}}', brl(ult['mrr'])))

with open('plano.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('plano.html gerado')
