# -*- coding: utf-8 -*-
"""Gera as páginas-resposta do site do MBA (uma pasta por pergunta, com index.html).

Uso:  python gerar_paginas.py
Cada página sai em <slug>/index.html, com o mesmo topo, rodapé e estilo da home,
dados estruturados (Article + FAQPage + BreadcrumbList) e assinatura da Dra. Aline.
Regras de texto: valor só com "pode receber", sem travessão, sem promessa de resultado.
Para mudar um texto, edite aqui e rode de novo. Depois atualize sitemap.xml e llms.txt.
"""
import html
import json
import re
from pathlib import Path

RAIZ = Path(__file__).parent
SITE = "https://mendesbalsamo.com.br"
DATA = "2026-12-01"
DATA_TXT = "1º de dezembro de 2026"

NOTA_VALOR = ("Valores de 2026: 50% do salário de benefício (Lei 8.213/91, art. 86, § 1º), entre o piso de "
              "R$ 1.621,00 e o teto de R$ 8.475,55 do INSS (Portaria Interministerial MPS/MF nº 13/2026). "
              "Atrasados limitados a 5 anos (art. 103, parágrafo único). O valor depende das contribuições "
              "de cada pessoa. Não há garantia de resultado.")

PAGINAS = [
    {
        "slug": "auxilio-acidente-valor-2026",
        "curto": "Valor em 2026",
        "titulo": "Valor do auxílio-acidente em 2026: quanto pode receber",
        "h1": "Quanto é o <em>auxílio-acidente</em> em 2026?",
        "descricao": "Em 2026 o auxílio-acidente pode ficar entre R$ 810,50 e R$ 4.237,78 por mês, pago junto com o salário. Veja como o INSS calcula, se tem 13º e até quando é pago.",
        "rotulo": "Valores",
        "valor": True,
        "resposta": "Em 2026, o auxílio-acidente pode ficar entre <strong>R$ 810,50 e R$ 4.237,78 por mês</strong>. O valor corresponde a 50% do salário de benefício, que é a média das contribuições da pessoa ao INSS. Ele pode ser recebido junto com o salário e segue até a aposentadoria.",
        "secoes": [
            ("Como o INSS calcula o valor", """
<p>O cálculo tem três passos:</p>
<ol>
<li>O INSS faz a <strong>média de todos os salários de contribuição</strong> desde julho de 1994. Essa média se chama salário de benefício (Emenda Constitucional 103/2019, art. 26).</li>
<li>O auxílio-acidente corresponde a <strong>50% dessa média</strong> (Lei 8.213/91, art. 86, § 1º).</li>
<li>O salário de benefício nunca fica abaixo do piso nem acima do teto do INSS (art. 29, § 2º). Em 2026, o piso é R$ 1.621,00 e o teto é R$ 8.475,55. Por isso o benefício pode ir de R$ 810,50 a R$ 4.237,78.</li>
</ol>
<div class="tabela"><table>
<caption>Exemplos ilustrativos (a média real depende do histórico de cada pessoa)</caption>
<thead><tr><th>Média das contribuições</th><th>Auxílio-acidente pode ficar em</th></tr></thead>
<tbody>
<tr><td>R$ 1.621,00 (piso)</td><td>R$ 810,50</td></tr>
<tr><td>R$ 2.500,00</td><td>R$ 1.250,00</td></tr>
<tr><td>R$ 4.000,00</td><td>R$ 2.000,00</td></tr>
<tr><td>R$ 8.475,55 (teto)</td><td>R$ 4.237,78</td></tr>
</tbody></table></div>
"""),
            ("Pode ser menor que o salário mínimo?", """
<p>Pode. O auxílio-acidente é o único benefício do INSS que pode ficar abaixo do salário mínimo. A Constituição garante o mínimo aos benefícios que substituem o salário (art. 201, § 2º). O auxílio-acidente tem natureza de indenização pela sequela e entra junto com o salário de quem continua trabalhando.</p>
"""),
            ("Desde quando o pagamento conta", """
<p>O benefício começa no <strong>dia seguinte ao fim do auxílio por incapacidade temporária</strong>, o antigo auxílio-doença (Lei 8.213/91, art. 86, § 2º). Muita gente teve alta do INSS com sequela e nunca recebeu o auxílio-acidente. Nesses casos, é possível pedir os meses que ficaram para trás, limitados aos <strong>últimos 5 anos</strong>.</p>
"""),
            ("Tem 13º e reajuste?", """
<p>Tem. Quem recebe auxílio-acidente também recebe o abono anual, o 13º do INSS (Lei 8.213/91, art. 40). O valor é reajustado todo ano, junto com os demais benefícios.</p>
"""),
            ("Até quando é pago", """
<p>Até a véspera de qualquer aposentadoria, ou até o falecimento. Ele não vira pensão para a família. Quando a pessoa se aposenta, o valor que recebia de auxílio-acidente entra no cálculo da aposentadoria. Veja como em <a href="/auxilio-acidente-e-aposentadoria/">auxílio-acidente e aposentadoria</a>.</p>
"""),
        ],
        "faq": [
            ("Qual o valor do auxílio-acidente em 2026?", "Em 2026, o auxílio-acidente pode ficar entre R$ 810,50 e R$ 4.237,78 por mês. Ele corresponde a 50% do salário de benefício, que é a média das contribuições ao INSS, limitada ao piso de R$ 1.621,00 e ao teto de R$ 8.475,55."),
            ("O auxílio-acidente pode ser menor que um salário mínimo?", "Pode. Como ele tem natureza de indenização pela sequela, a garantia do salário mínimo não se aplica. O menor valor possível em 2026 é R$ 810,50."),
            ("Quem recebe auxílio-acidente tem 13º?", "Sim. Quem recebe auxílio-acidente também recebe o abono anual do INSS, conforme o art. 40 da Lei 8.213/91."),
            ("Dá para receber atrasados do auxílio-acidente?", "Dá para pedir. Se o benefício deveria ter começado logo depois da alta do auxílio-doença, os meses que ficaram para trás podem ser cobrados, limitados aos últimos 5 anos."),
        ],
    },
    {
        "slug": "acidente-de-moto-auxilio-acidente",
        "curto": "Acidente de moto",
        "titulo": "Acidente de moto dá direito ao auxílio-acidente?",
        "h1": "Acidente de moto dá direito ao <em>auxílio-acidente</em>?",
        "descricao": "Acidente de moto pode dar direito ao auxílio-acidente do INSS, mesmo fora do trabalho. Veja quem tem direito, o caso do motoboy e de aplicativo e quais documentos ajudam.",
        "rotulo": "Quem tem direito",
        "valor": False,
        "resposta": "Pode dar. A lei vale para acidente <strong>de qualquer natureza</strong>, inclusive de moto e fora do horário de trabalho. Na data do acidente, a pessoa precisava ser segurada com direito ao benefício (por exemplo, com carteira assinada) e ter ficado com uma sequela que reduz a capacidade para o trabalho que fazia.",
        "secoes": [
            ("Os 3 pontos que o INSS confere", """
<ol>
<li><strong>Tipo de segurado na data do acidente.</strong> Têm direito o empregado com carteira assinada, o empregado doméstico, o trabalhador avulso e o segurado especial da roça (Lei 8.213/91, art. 18, § 1º). Vale também para quem estava no período de graça, os meses logo depois de sair de um emprego.</li>
<li><strong>Sequela permanente.</strong> Depois do tratamento, ficou alguma limitação: perda de movimento no joelho ou no punho, perna mais curta, placa e parafusos que limitam o esforço, amputação de um dedo.</li>
<li><strong>Redução da capacidade para o trabalho de antes.</strong> A pessoa continua trabalhando, mas com mais esforço ou com limitação. O benefício foi feito para essa situação.</li>
</ol>
<p>O auxílio-acidente <strong>não exige carência</strong>, ou seja, não pede um número mínimo de contribuições (art. 26, inciso I). Um único mês de carteira assinada antes do acidente já pode bastar.</p>
"""),
            ("Acidente indo ou voltando do trabalho", """
<p>O acidente no trajeto entre a casa e o trabalho é tratado como acidente de trabalho (art. 21, inciso IV, alínea d). Para o auxílio-acidente, o direito existe nos dois casos, no trajeto ou num passeio de fim de semana. A diferença aparece em outros pontos: no acidente de trabalho, o empregado tem 12 meses de estabilidade depois da alta (art. 118) e a empresa deve emitir a CAT, a Comunicação de Acidente de Trabalho.</p>
"""),
            ("Motoboy e entregador de aplicativo", """
<p>Com carteira assinada, o motoboy pode ter direito como qualquer empregado. Quem trabalha só pelo aplicativo, sem registro ou como MEI, em regra fica de fora, porque o contribuinte individual não está na lista de quem recebe o auxílio-acidente. Há uma exceção que vale conferir: se o acidente aconteceu poucos meses depois de sair de um emprego com carteira, a pessoa ainda pode estar no período de graça.</p>
"""),
            ("Documentos que ajudam", """
<ul>
<li>Boletim de ocorrência do acidente</li>
<li>Ficha de atendimento do pronto-socorro ou do hospital</li>
<li>Exames (raio-x, tomografia, ressonância) e relatórios do ortopedista</li>
<li>Carta de alta do INSS, se recebeu auxílio-doença</li>
<li>Carteira de trabalho e, se foi no trabalho ou no trajeto, a CAT</li>
</ul>
<p>Não tem todos? Tudo bem. A equipe confere o que você já tem e diz o que falta.</p>
"""),
        ],
        "faq": [
            ("Acidente de moto fora do trabalho dá direito ao auxílio-acidente?", "Pode dar. A Lei 8.213/91 fala em acidente de qualquer natureza. O que importa é a pessoa ser segurada com direito ao benefício na data do acidente, como quem tem carteira assinada, e ter ficado com sequela que reduz a capacidade para o trabalho."),
            ("Entregador de aplicativo tem direito ao auxílio-acidente?", "Em regra, não, quando trabalha sem carteira assinada ou como MEI, porque o contribuinte individual não tem direito a esse benefício. Com carteira assinada, ou no período de graça depois de um emprego registrado, pode ter."),
            ("Precisa de tempo mínimo de contribuição para o auxílio-acidente?", "Não. O auxílio-acidente não exige carência, conforme o art. 26, inciso I, da Lei 8.213/91."),
        ],
    },
    {
        "slug": "inss-negou-auxilio-acidente",
        "curto": "INSS negou",
        "titulo": "INSS negou o auxílio-acidente: o que fazer",
        "h1": "O INSS negou o <em>auxílio-acidente</em>. E agora?",
        "descricao": "O INSS negou o seu auxílio-acidente? Veja como ler o motivo, o prazo de 30 dias para recurso, quando vale ir à Justiça e o que fazer se o prazo já passou.",
        "rotulo": "Pedido negado",
        "valor": False,
        "resposta": "A negativa pode ser contestada de duas formas: <strong>recurso no próprio INSS</strong>, em até 30 dias depois de saber da decisão, ou <strong>ação na Justiça</strong>, com perícia feita por um médico nomeado pelo juiz. O melhor caminho depende do motivo escrito na carta de decisão.",
        "secoes": [
            ("Primeiro passo: ler o motivo", """
<p>No aplicativo ou no site Meu INSS, abra <strong>Consultar pedidos</strong> e baixe a carta de decisão. Os motivos mais comuns são:</p>
<ul>
<li><strong>"Não constatada redução da capacidade":</strong> o perito do INSS entendeu que a sequela não atrapalha o trabalho.</li>
<li><strong>"Perda da qualidade de segurado":</strong> o INSS entendeu que, na data do acidente, a pessoa não estava coberta.</li>
<li><strong>Falta de documento</strong> ou exigência não cumprida no prazo.</li>
</ul>
<p>Cada motivo pede uma resposta diferente. Negativa por perícia costuma depender de laudos médicos melhores. Negativa por qualidade de segurado depende de provar o vínculo de trabalho.</p>
"""),
            ("Recurso no INSS: 30 dias", """
<p>O recurso vai para o Conselho de Recursos da Previdência Social e é feito pelo próprio Meu INSS. O prazo é de <strong>30 dias a partir da ciência da decisão</strong> (Decreto 3.048/99, art. 305, § 1º). É gratuito, mas costuma levar meses.</p>
"""),
            ("Ação na Justiça", """
<p>Na ação, a perícia é feita por um médico nomeado pelo juiz, sem ligação com o INSS. Acidente comum (trânsito, casa, lazer) vai para a Justiça Federal, e causas de até 60 salários mínimos correm no Juizado Especial Federal. Acidente de trabalho e doença causada pelo trabalho vão para a Justiça Estadual (Constituição, art. 109, inciso I).</p>
<p>Para entrar na Justiça, é preciso ter feito o pedido ao INSS antes, mas <strong>não é obrigatório ter recorrido</strong> dentro do INSS. Foi o que decidiu o Supremo Tribunal Federal no Tema 350.</p>
"""),
            ("O prazo de 30 dias já passou", """
<p>Ainda há caminho. Dá para fazer um novo pedido ou ir direto à Justiça com base no pedido negado. O que se perde com o tempo são as parcelas: os atrasados ficam limitados aos <strong>últimos 5 anos</strong> (Lei 8.213/91, art. 103, parágrafo único).</p>
"""),
            ("Muita gente nem chegou a pedir", """
<p>Pela lei, o auxílio-acidente deveria começar no dia seguinte à alta do auxílio-doença quando sobra sequela (art. 86, § 2º). Na prática, o INSS dá a alta e não concede o benefício. Se você recebeu auxílio-doença por causa de um acidente e voltou ao trabalho com limitação, vale conferir.</p>
"""),
        ],
        "faq": [
            ("Qual o prazo para recorrer quando o INSS nega o auxílio-acidente?", "O prazo do recurso administrativo é de 30 dias a partir da ciência da decisão, conforme o art. 305, § 1º, do Decreto 3.048/99. Depois disso, ainda é possível fazer novo pedido ou entrar na Justiça."),
            ("Preciso recorrer no INSS antes de entrar na Justiça?", "Não. É preciso ter feito o pedido ao INSS, mas não é obrigatório esgotar os recursos administrativos, conforme decidiu o STF no Tema 350."),
            ("Na Justiça a perícia é feita pelo INSS?", "Não. Na ação judicial, a perícia é feita por um médico nomeado pelo juiz, sem ligação com o INSS."),
            ("Qual Justiça julga o auxílio-acidente?", "Acidente comum vai para a Justiça Federal. Acidente de trabalho e doença ocupacional vão para a Justiça Estadual, conforme o art. 109, inciso I, da Constituição."),
        ],
    },
    {
        "slug": "empregada-domestica-auxilio-acidente",
        "curto": "Empregada doméstica",
        "titulo": "Empregada doméstica tem direito ao auxílio-acidente?",
        "h1": "Empregada doméstica tem direito ao <em>auxílio-acidente</em>?",
        "descricao": "Empregada doméstica tem direito ao auxílio-acidente do INSS desde 2015. Veja quem conta como doméstica, o caso da diarista e o que fazer se a carteira não foi assinada.",
        "rotulo": "Quem tem direito",
        "valor": False,
        "resposta": "Tem. A Lei Complementar 150/2015 incluiu o empregado doméstico entre os segurados com direito ao auxílio-acidente. Vale para acidentes a partir de <strong>2 de junho de 2015</strong>, no trabalho, em casa ou no trânsito, para quem trabalhava como doméstica na data do acidente.",
        "secoes": [
            ("Quem conta como empregada doméstica", """
<p>É quem trabalha <strong>mais de 2 dias por semana</strong> para a mesma pessoa ou família, na casa dela, numa atividade sem fins lucrativos (Lei Complementar 150/2015, art. 1º). Entram aqui:</p>
<ul>
<li>Empregada doméstica, faxineira fixa e cozinheira</li>
<li>Babá e cuidadora de idoso</li>
<li>Caseiro, jardineiro e motorista particular</li>
</ul>
<p>O registro é feito pelo patrão no eSocial Doméstico, que também recolhe o INSS.</p>
"""),
            ("E a diarista?", """
<p>Quem trabalha até 2 dias por semana na mesma casa é considerada diarista. Ela contribui como autônoma ou MEI e, em regra, <strong>fica de fora</strong> do auxílio-acidente. A exceção é o período de graça: se o acidente aconteceu poucos meses depois de sair de um emprego registrado, ainda pode haver direito.</p>
"""),
            ("O patrão não assinou a carteira", """
<p>Acontece muito. Se o trabalho tinha cara de emprego doméstico (mais de 2 dias por semana, com horário e salário), o vínculo pode ser reconhecido na Justiça do Trabalho. Esse reconhecimento pode abrir caminho para o benefício no INSS. Cada caso precisa de análise dos documentos e das provas, como mensagens, comprovantes de pagamento e testemunhas.</p>
"""),
            ("Acidente em casa também conta", """
<p>Conta. A queda da escada no trabalho, o corte na cozinha, a queda de moto no fim de semana: o que importa é ter ficado com uma sequela permanente que dificulta o trabalho de antes. E a doméstica pode receber o auxílio-acidente <strong>junto com o salário</strong>, sem precisar parar de trabalhar.</p>
"""),
        ],
        "faq": [
            ("Empregada doméstica tem direito ao auxílio-acidente?", "Sim. Desde a Lei Complementar 150/2015, o empregado doméstico tem direito ao auxílio-acidente, para acidentes a partir de 2 de junho de 2015."),
            ("Diarista tem direito ao auxílio-acidente?", "Em regra, não. Quem trabalha até 2 dias por semana na mesma casa contribui como autônomo ou MEI, categorias que não têm direito ao auxílio-acidente. A exceção é o período de graça depois de um emprego registrado."),
            ("Babá e cuidadora de idoso contam como empregada doméstica?", "Sim, quando trabalham mais de 2 dias por semana para a mesma família, na casa dela. Caseiro, jardineiro e motorista particular também contam."),
        ],
    },
    {
        "slug": "auxilio-acidente-e-aposentadoria",
        "curto": "Aposentadoria",
        "titulo": "Auxílio-acidente e aposentadoria: dá para receber os dois?",
        "h1": "Auxílio-acidente e aposentadoria: dá para <em>receber os dois</em>?",
        "descricao": "Em regra, o auxílio-acidente acaba quando a pessoa se aposenta, mas o valor dele entra no cálculo da aposentadoria. Veja quem pode acumular e o caso de quem já é aposentado.",
        "rotulo": "Aposentadoria",
        "valor": False,
        "resposta": "Em regra, não. O auxílio-acidente é pago até a véspera da aposentadoria. Em compensação, o valor recebido de auxílio-acidente <strong>entra no cálculo da aposentadoria</strong>, somado aos salários, e pode aumentar o valor dela.",
        "secoes": [
            ("Por que o benefício acaba na aposentadoria", """
<p>Até 1997, o auxílio-acidente era vitalício. A Lei 9.528/1997 mudou a regra: desde 11 de novembro de 1997, ele é pago até a véspera de qualquer aposentadoria (Lei 8.213/91, art. 86, § 1º).</p>
"""),
            ("Quem ainda pode receber os dois", """
<p>Só quem teve a lesão <strong>e</strong> se aposentou antes de 11 de novembro de 1997. É o que diz a Súmula 507 do Superior Tribunal de Justiça. Para quem se acidentou ou se aposentou depois dessa data, os dois não se acumulam.</p>
"""),
            ("Como o auxílio-acidente aumenta a aposentadoria", """
<p>O valor mensal do auxílio-acidente <strong>integra o salário de contribuição</strong> para o cálculo de qualquer aposentadoria (Lei 8.213/91, art. 31). Na prática, ele é somado ao salário de cada mês em que foi pago:</p>
<div class="tabela"><table>
<caption>Exemplo ilustrativo de um mês</caption>
<thead><tr><th>Salário</th><th>Auxílio-acidente</th><th>Conta na média da aposentadoria</th></tr></thead>
<tbody><tr><td>R$ 3.000,00</td><td>R$ 1.000,00</td><td>R$ 4.000,00</td></tr></tbody>
</table></div>
<p>A soma respeita o teto do INSS. Quanto mais meses com auxílio-acidente, maior pode ficar a média usada na aposentadoria.</p>
"""),
            ("Já sou aposentado e me acidentei", """
<p>O aposentado que volta a trabalhar e sofre um acidente <strong>não tem direito</strong> ao auxílio-acidente. A lei garante a ele só o salário-família e a reabilitação profissional (Lei 8.213/91, art. 18, § 2º).</p>
"""),
            ("Vale a pena pedir perto de se aposentar?", """
<p>Pode valer. Além das parcelas mensais até a aposentadoria, há os atrasados, limitados aos últimos 5 anos, e o efeito na média da aposentadoria. Antes de pedir a aposentadoria, convém conferir se havia direito ao auxílio-acidente que nunca foi pago.</p>
"""),
        ],
        "faq": [
            ("Dá para acumular auxílio-acidente e aposentadoria?", "Em regra, não. Desde 11 de novembro de 1997, o auxílio-acidente é pago até a véspera da aposentadoria. Só acumula quem teve a lesão e se aposentou antes dessa data, conforme a Súmula 507 do STJ."),
            ("O auxílio-acidente entra no cálculo da aposentadoria?", "Sim. O valor mensal do auxílio-acidente integra o salário de contribuição para o cálculo de qualquer aposentadoria, conforme o art. 31 da Lei 8.213/91, respeitado o teto do INSS."),
            ("Aposentado que volta a trabalhar tem direito ao auxílio-acidente?", "Não. O aposentado que volta a trabalhar tem direito só ao salário-família e à reabilitação profissional, conforme o art. 18, § 2º, da Lei 8.213/91."),
        ],
    },
]

SVG_DEFS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="i-wpp" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1.1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.6-.3z"/></symbol>
    <symbol id="i-seta" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" d="M4 12h15m-6-6 6 6-6 6"/></symbol>
  </defs>
</svg>"""


def texto_puro(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def pagina(p):
    url = f"{SITE}/{p['slug']}/"
    h1_puro = texto_puro(p["h1"])
    grafo = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": url + "#artigo",
                "headline": h1_puro,
                "description": p["descricao"],
                "inLanguage": "pt-BR",
                "datePublished": DATA,
                "dateModified": DATA,
                "mainEntityOfPage": url,
                "image": f"{SITE}/img/aline-retrato.webp",
                "author": {
                    "@type": "Person", "@id": f"{SITE}/#aline", "name": "Aline Mendes Bálsamo",
                    "honorificPrefix": "Dra.", "jobTitle": "Advogada", "identifier": "OAB/SP 487.552",
                    "url": f"{SITE}/",
                },
                "publisher": {"@type": "LegalService", "@id": f"{SITE}/#escritorio", "name": "Mendes Bálsamo Advogados", "url": f"{SITE}/"},
                "about": {"@type": "GovernmentService", "name": "Auxílio-acidente", "provider": {"@type": "GovernmentOrganization", "name": "Instituto Nacional do Seguro Social (INSS)"}},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in p["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Auxílio-acidente", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": h1_puro, "item": url},
                ],
            },
        ],
    }
    secoes = "\n".join(
        f'<section class="revela"><h2>{h}</h2>{corpo.strip()}</section>' for h, corpo in p["secoes"]
    )
    faq = "\n".join(
        f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in p["faq"]
    )
    outras = "\n".join(
        f'<a href="/{o["slug"]}/" class="guia"><span>{html.escape(o["rotulo"])}</span><strong>{texto_puro(o["h1"])}</strong><svg><use href="#i-seta"/></svg></a>'
        for o in PAGINAS if o["slug"] != p["slug"]
    )
    nota = f'<p class="nota-lei">{NOTA_VALOR}</p>' if p["valor"] else ""
    origem = "artigo-" + p["slug"]
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p['titulo'])} | Dra. Aline Mendes Bálsamo</title>
<meta name="description" content="{html.escape(p['descricao'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#080909">
<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{html.escape(h1_puro)}">
<meta property="og:description" content="{html.escape(p['descricao'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/aline-retrato.webp">
<meta property="article:published_time" content="{DATA}">
<meta property="article:modified_time" content="{DATA}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fontes/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fontes/montserrat-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/estilo.css">
<script type="application/ld+json">
{json.dumps(grafo, ensure_ascii=False, indent=1)}
</script>
</head>
<body class="pg-artigo">

{SVG_DEFS}

<header class="topo" id="topo">
  <a href="/" class="marca" aria-label="Mendes Bálsamo Advogados, início">
    <span class="marca-sigla">M<em>B</em>A</span>
    <span class="marca-nome">Mendes Bálsamo<small>Advogados</small></span>
  </a>
  <nav class="menu" aria-label="Seções">
    <a href="/#direito">Quem tem direito</a>
    <a href="/#valores">Valores</a>
    <a href="/#aline">Dra. Aline</a>
    <a href="/#guias">Guias</a>
  </nav>
  <a class="btn btn-wpp btn-pq" data-wpp="topo-{p['slug']}" href="https://wa.me/5511955035495"><svg><use href="#i-wpp"/></svg><span>Falar no WhatsApp</span></a>
  <span class="progresso" aria-hidden="true"></span>
</header>

<main>
<article>
<header class="artigo-topo">
  <nav class="trilha" aria-label="Você está em"><a href="/">Auxílio-acidente</a><span aria-hidden="true">/</span><span>{html.escape(p['curto'])}</span></nav>
  <p class="selo-topo"><span class="pulso"></span>{html.escape(p['rotulo'])}</p>
  <h1>{p['h1']}</h1>
  <p class="artigo-meta">Por <strong>Dra. Aline Mendes Bálsamo</strong> · <span class="oab">OAB/SP 487.552</span> · Atualizado em <time datetime="{DATA}">{DATA_TXT}</time></p>
</header>

<div class="artigo-corpo claro">
  <div class="resposta">
    <p class="resposta-rot">Resposta curta</p>
    <p>{p['resposta']}</p>
  </div>

{secoes}

  <aside class="artigo-chamada revela">
    <p class="cab-rot">Quer saber se o seu caso tem direito?</p>
    <p class="artigo-chamada-tit">Mande a sua situação e a equipe da Dra. Aline confere.</p>
    <a class="btn btn-wpp btn-gd" data-wpp="{origem}" href="https://wa.me/5511955035495"><svg><use href="#i-wpp"/></svg><span>Falar no WhatsApp</span><i class="brilho"></i></a>
  </aside>

  <section class="artigo-faq revela">
    <h2>Perguntas frequentes</h2>
    <div class="faq">
{faq}
    </div>
  </section>

  <aside class="autora revela">
    <img src="/img/aline-retrato.webp" alt="Dra. Aline Mendes Bálsamo" width="900" height="1350" loading="lazy">
    <div>
      <p class="cab-rot">Quem escreve</p>
      <p class="autora-nome">Dra. Aline Mendes Bálsamo</p>
      <p>Advogada inscrita na OAB/SP sob o nº 487.552, à frente do Mendes Bálsamo Advogados, escritório dedicado ao auxílio-acidente do INSS.</p>
    </div>
  </aside>

  {nota}
</div>
</article>

<section class="secao escuro guias-sec" id="guias">
  <div class="cab">
    <p class="cab-rot">Outras respostas</p>
    <h2 class="revela">Continue lendo</h2>
  </div>
  <div class="guias">
{outras}
    <a href="/" class="guia"><span>Página principal</span><strong>Auxílio-acidente: quem tem direito e como pedir</strong><svg><use href="#i-seta"/></svg></a>
  </div>
</section>
</main>

<footer class="rodape">
  <div class="rodape-marca">
    <span class="marca-sigla">M<em>B</em>A</span>
    <p><strong>Mendes Bálsamo Advogados</strong><br>Mendes Bálsamo Sociedade Individual de Advocacia<br>Dra. Aline Mendes Bálsamo · OAB/SP 487.552</p>
  </div>
  <p class="rodape-aviso">Conteúdo informativo, de acordo com o Provimento nº 205/2021 do Conselho Federal da OAB. As informações desta página não substituem a análise individual do caso. Não há garantia de resultado nem de prazo: a concessão do benefício depende de requisitos legais, de documentos e de perícia.</p>
  <p class="rodape-pe">© <span id="ano">2026</span> Mendes Bálsamo Advogados</p>
</footer>

<a class="flutua" data-wpp="flutuante-{p['slug']}" href="https://wa.me/5511955035495" aria-label="Falar no WhatsApp"><svg><use href="#i-wpp"/></svg><span>Fale com a advogada</span></a>

<script src="/config.js"></script>
<script src="/pagina.js"></script>
</body>
</html>
"""


def main():
    for p in PAGINAS:
        pasta = RAIZ / p["slug"]
        pasta.mkdir(exist_ok=True)
        conteudo = pagina(p)
        assert "—" not in conteudo and "–" not in conteudo, f"travessão em {p['slug']}"
        (pasta / "index.html").write_text(conteudo, encoding="utf-8")
        print("ok", p["slug"])


if __name__ == "__main__":
    main()
