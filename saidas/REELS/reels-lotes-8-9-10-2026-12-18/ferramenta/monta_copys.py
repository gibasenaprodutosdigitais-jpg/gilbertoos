"""Monta copys.json dos lotes 8, 9 e 10: capa viral (ETIQUETA::headline), títulos e legenda da equipe ajustada."""
import json, os, re
L = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASS = "Gilberto Sena | Fundador e CEO do Grupo Sena\nInstagram: @gilbertosenaoficial"
# fonte: (lote, slug, etiqueta::capa, título curto, título do YouTube, clima)
D = {
 "g63": (8, "ninguem-cria-nada-do-nada", "FÉ E CINEMA::Por trás de todo filme|tem *algo divino.*", "Ninguém cria nada do nada", "Ninguém cria nada do nada: o que existe por trás de todo filme", "inspirador"),
 "g64": (8, "nao-existe-voltar-no-tempo", "VINGADORES::O maior erro dos Vingadores:|*mexer no tempo.*", "Não existe voltar no tempo", "O maior erro dos Vingadores e a lição sobre o seu passado", "neutro"),
 "g65": (8, "depressao-e-excesso-de-passado", "SAÚDE MENTAL::Depressão é|*excesso de passado.*", "Depressão é excesso de passado", "Depressão é excesso de passado. Ansiedade é excesso de futuro", "tenso"),
 "g66": (8, "o-thanos-e-o-diluvio", "TEORIA MARVEL::O Thanos|*era o dilúvio.*", "O Thanos é o dilúvio", "O Thanos representa o dilúvio: uma leitura do universo Marvel", "tenso"),
 "g67": (8, "tony-stark-doutor-destino", "TEORIA MARVEL::Tony Stark vai virar|*o Doutor Destino.*", "Tony Stark vai virar o Doutor Destino", "Minha teoria: o Tony Stark vai virar o Doutor Destino", "neutro"),
 "g69": (8, "no-terceiro-dia-ressuscitar", "FÉ::No terceiro dia eu tenho|*obrigação de ressuscitar.*", "No terceiro dia eu tenho obrigação de ressuscitar", "No terceiro dia eu tenho obrigação de ressuscitar", "inspirador"),
 "g70": (8, "quem-dobra-a-colher-e-voce", "MATRIX::Quem dobra a colher|*é você.*", "Quem dobra a colher é você", "Quem dobra a colher é você: a lição de Matrix sobre escolhas", "neutro"),
 "g71": (9, "para-choque-do-motoboy", "MOTOBOY::O para-choque do motoboy|era *a testa dele.*", "O para-choque do motoboy era a testa dele", "O para-choque do motoboy era a testa dele: onde eu aprendi resiliência", "inspirador"),
 "g72": (9, "eu-quebrei-sete-vezes", "HISTÓRIA REAL::Eu quebrei|*sete vezes.*", "Eu quebrei sete vezes", "Eu quebrei sete vezes. A primeira foi com uma moto alugada", "tenso"),
 "g73": (9, "primeiro-ministerio-familia", "FAMÍLIA::Seu primeiro ministério|é *a sua família.*", "Seu primeiro ministério é a sua família", "O primeiro G é a gestão de si: seu primeiro ministério é a família", "inspirador"),
 "g74": (9, "quem-paga-imposto-e-o-consumidor", "IMPOSTO::Empresário, quem paga|o imposto *não é você.*", "Quem paga imposto é o consumidor", "Quem paga imposto não é o empresário. É o consumidor", "dinheiro"),
 "g75": (9, "posicionamento-desleal", "MÉDICOS::Não é concorrência desleal.|*É posicionamento.*", "Não é concorrência desleal, é posicionamento desleal", "Não é concorrência desleal. É posicionamento desleal", "dinheiro"),
 "g76": (9, "ganancia-medo-e-polemica", "MARKETING::Ganância, medo e polêmica:|*o marketing de hoje.*", "Ganância, medo e polêmica", "Ganância, medo e polêmica: os três pilares do marketing de hoje", "tenso"),
 "g77": (9, "voce-nao-sabe-quem-esta-do-outro-lado", "RESPONSABILIDADE::Você não sabe quem está|*do outro lado.*", "Você não sabe quem está do outro lado", "Você não sabe quem está do outro lado da tela", "tenso"),
 "g78": (9, "a-divida-foi-paga-na-cruz", "DÍVIDAS::Dívida não existe.|*Existe conta atrasada.*", "A dívida foi paga na cruz", "Não existe dívida, existem contas atrasadas", "dinheiro"),
 "g79": (9, "paraguai-e-crime", "ALERTA::Mudar pro Paraguai|e operar aqui *é crime.*", "Mudar pro Paraguai e operar aqui é crime", "Mudar o domicílio fiscal pro Paraguai e operar no Brasil é crime", "tenso"),
 "g80": (9, "seja-obcecado", "MENTALIDADE::Seja|*obcecado.*", "Seja obcecado", "Seja obcecado: pelo seu sucesso, pela sua família", "inspirador"),
 "g81": (10, "infancia-de-menino-de-rei", "HISTÓRIA REAL::De menino de rei|a *dividir um ovo pra quatro.*", "Infância de menino de rei", "Até os 8 anos eu tive infância de menino de rei. Depois, um ovo pra quatro", "tenso"),
 "g82": (10, "cuidado-devolucao-voluntaria", "CUIDADO::Vai devolver o bem ao banco?|*Leia isso antes.*", "Cuidado com a devolução voluntária", "Cuidado com a devolução voluntária de bem financiado", "tenso"),
 "g83": (10, "salario-da-fiat-plano-collor", "PLANO COLLOR::De 15 salários mínimos|*para 3.*", "O salário da Fiat era 15 mínimos e virou 3", "O salário da Fiat era 15 mínimos e virou 3 com o Plano Collor", "dinheiro"),
 "g84": (10, "negocio-tem-que-ter-papel", "LIÇÃO::Fechei negócio de boca.|*Perdi tudo.*", "Negócio tem que ter papel", "Negócio tem que ter papel: a história do carrinho de cachorro-quente", "tenso"),
 "g85": (10, "nao-pagar-funcionario-e-inadmissivel", "CARÁTER::Deixar de pagar funcionário|é *inadmissível.*", "Deixar de pagar funcionário é inadmissível", "Deixar de pagar funcionário e fornecedor é inadmissível", "tenso"),
 "g86": (10, "mentor-de-palco-48-leis", "MENTOR DE PALCO::Leu um livro|e *virou mentor.*", "O mentor de palco que leu As 48 Leis do Poder", "O mentor de palco que leu As 48 Leis do Poder", "neutro"),
 "g87": (10, "eu-sou-igreja", "FÉ::Anos preso numa instituição|até entender: *eu sou igreja.*", "Até entender que eu sou igreja", "Fiquei anos preso numa instituição até entender que eu sou igreja", "inspirador"),
 "g88": (10, "limado-do-louvor", "HISTÓRIA REAL::Fui limado|*do louvor da igreja.*", "Fui limado do louvor da igreja", "Fui limado do louvor da igreja porque queria tocar Oficina G3", "neutro"),
 "g89": (10, "o-que-e-quebrar", "MERCADO::Quebrar|*não é o fim.*", "O que é quebrar", "O que é quebrar? Não é chegar no fim", "neutro"),
 "g90": (10, "silencio-dos-bons", "POSICIONAMENTO::O silêncio dos bons é|*o sucesso dos maus.*", "O silêncio dos bons é o sucesso dos maus", "O silêncio dos bons é o sucesso dos maus: por que eu decidi falar", "tenso"),
 "g91": (10, "player-de-palco-reforma", "REFORMA TRIBUTÁRIA::O player de palco que|*apavora com a reforma.*", "O player de palco que apavora com a reforma", "O player de palco que apavora todo mundo com a reforma tributária", "tenso"),
 "g92": (10, "proposito-na-dor", "PROPÓSITO::Seu propósito está|*na dor que você passou.*", "O propósito está na dor que você passou", "O propósito está na dor que você passou", "inspirador"),
 "g93": (10, "medicos-imersao-mentoria", "MÉDICOS::Faturavam meio milhão.|*Hoje, nem 150 mil.*", "Entraram em imersão e mentoria e hoje não faturam 150 mil", "Faturavam meio milhão, entraram em mentorias e hoje não faturam 150 mil", "dinheiro"),
 "g94": (10, "toda-mudanca-e-traumatica", "REFORMA TRIBUTÁRIA::Toda mudança é traumática.|*Mas é benéfica.*", "Toda mudança é traumática, mas é benéfica", "Toda mudança é traumática, mas a longo prazo é benéfica: a reforma", "dinheiro"),
 "g95": (10, "empresa-nao-e-sobre-voce", "LIDERANÇA::Empresa|*não é sobre você.*", "Empresa não é sobre você", "Empresa não é sobre você: é sobre as famílias que dependem dela", "neutro"),
 "g96": (10, "biscoito-80-centavos", "PREÇO::Custa 80 centavos.|*Vende a R$ 2,50.*", "Faz a 80 centavos e vende a R$ 2,50", "Ela faz o biscoito a 80 centavos e vende a R$ 2,50: precificação", "dinheiro"),
 "g97": (10, "nao-e-mesquinharia-e-planejamento", "DINHEIRO::Não é mesquinharia.|*É planejamento.*", "Não é mesquinharia, é planejamento", "Não é mesquinharia, é planejamento: até a viagem tem cálculo", "dinheiro"),
 "g98": (10, "network-ou-conexao", "CONEXÃO::Não acredito em network.|*Acredito em conexão.*", "Não acredito em network, acredito em conexão", "Eu não acredito em network. Eu acredito em conexão", "inspirador"),
 "g99": (10, "missao-imposto-atrasado", "DÍVIDAS::Imposto atrasado e nome sujo?|*Eu sei o caminho.*", "Minha missão é com quem está com imposto atrasado", "A minha missão é com quem está com imposto atrasado e nome sujo", "dinheiro"),
}
SEGURADOS = {"g77"}  # história sensível de um cliente: só vai pra fila com a palavra dele
ordem = open(os.environ["ORDEM"]).read().split()
out = []
for f in ordem:
    lote, slug, capa, tit, yt, clima = D[f]
    leg = open(f"{L}/legendas-que-vieram/{f}.txt", encoding="utf-8").read().strip()
    leg = re.sub(r"Siga @gilbertosenaoficial para mais conteúdos incríveis todos os dias\.", ASS, leg)
    leg = leg.replace("Essa semana eu fiquei pensando", "Eu fiquei pensando")
    tags = [t.strip("#") for t in re.findall(r"#[^\W\d]\w*", leg)]
    assert ASS in leg and len(leg) < 2200 and len(yt) <= 100, f
    out.append({"fonte": f, "grupo": f"lote-{lote}", "slug": slug, "titulo": tit, "capa": capa, "youtube_titulo": yt,
                "legenda": leg, "tags": tags, "clima": clima, "arquivo": f"lote{lote}-{f[1:]}-{slug}.mp4",
                "segurado": f in SEGURADOS})
json.dump(out, open(f"{L}/copys.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "copys;", sum(c["segurado"] for c in out), "segurado(s)")
