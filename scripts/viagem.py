#!/usr/bin/env python3
"""Cotação de viagem pelo SerpApi (Google Voos e Google Hotéis).

Usado pela skill /viagem. Sem dependências além do Python.

O código de acesso NÃO fica no repositório: lê de SERPAPI_KEY ou de
~/.config/gilbertoos/serpapi_key (só no notebook).

Comandos (cada busca gasta 1 das 250 do mês, menos `saldo`):
  saldo
  voo       --de CNF,PLU --para GRU,CGH --ida 2027-01-15 [--volta 2027-01-20]
            [--adultos 1] [--criancas 0] [--classe economica|premium|executiva|primeira]
            [--direto] [--max 8]
  volta     (mesmos dados do voo) --token DEPARTURE_TOKEN   -> opções de volta
  portais   (mesmos dados do voo) --token BOOKING_TOKEN     -> preço do mesmo voo em cada site
  hotel     --onde "Rio de Janeiro" --entrada 2027-01-15 --saida 2027-01-18
            [--adultos 2] [--criancas 0] [--estrelas 3,4,5] [--nota 8] [--max 8]
            [--temporada]  (casa/apartamento de temporada em vez de hotel)
  hotel-portais --token PROPERTY_TOKEN (mesmos dados do hotel) -> preço do hotel em cada site
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = "https://serpapi.com/search.json"
CLASSES = {"economica": 1, "premium": 2, "executiva": 3, "primeira": 4}


def chave():
    k = os.environ.get("SERPAPI_KEY")
    if not k:
        p = os.path.expanduser("~/.config/gilbertoos/serpapi_key")
        if os.path.exists(p):
            k = open(p).read().strip()
    if not k:
        sys.exit("SEM_CHAVE: código do SerpApi não encontrado neste aparelho.")
    return k


def chamar(params, url=BASE):
    params = {k: v for k, v in params.items() if v not in (None, "", False)}
    params["api_key"] = chave()
    q = urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(f"{url}?{q}", timeout=90) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        d = json.loads(e.read() or b"{}")
    if d.get("error"):
        sys.exit("ERRO: " + d["error"])
    return d


def brl(v):
    if v is None:
        return "?"
    return "R$ " + f"{v:,.0f}".replace(",", ".")


def horas(m):
    if not m:
        return "?"
    return f"{m // 60}h{m % 60:02d}"


def base_voo(a):
    p = {
        "engine": "google_flights",
        "departure_id": a.de,
        "arrival_id": a.para,
        "outbound_date": a.ida,
        "return_date": a.volta,
        "type": 1 if a.volta else 2,
        "adults": a.adultos,
        "children": a.criancas or None,
        "travel_class": CLASSES[a.classe],
        "stops": 1 if a.direto else None,
        "currency": "BRL",
        "hl": "pt-br",
        "gl": "br",
        "sort_by": 2,
    }
    return p


def mostrar_voos(d, a, rotulo):
    lista = (d.get("best_flights") or []) + (d.get("other_flights") or [])
    lista.sort(key=lambda f: f.get("price") or 10**9)
    print(f"== {rotulo} ==")
    for i, f in enumerate(lista[: a.max], 1):
        trechos = f.get("flights", [])
        cias = " + ".join(dict.fromkeys(t.get("airline", "?") for t in trechos))
        saida = trechos[0]["departure_airport"] if trechos else {}
        chegada = trechos[-1]["arrival_airport"] if trechos else {}
        paradas = len(trechos) - 1
        escalas = ", ".join(l.get("id", "?") + " " + horas(l.get("duration")) for l in f.get("layovers", []))
        print(
            f"{i}. {brl(f.get('price'))} | {cias} | {saida.get('id')} {saida.get('time','')[-5:]}"
            f" -> {chegada.get('id')} {chegada.get('time','')[-5:]} ({chegada.get('time','')[:10]})"
            f" | {horas(f.get('total_duration'))} | "
            + ("direto" if paradas == 0 else f"{paradas} parada(s): {escalas}")
        )
        if f.get("departure_token"):
            print(f"   token_volta: {f['departure_token']}")
        if f.get("booking_token"):
            print(f"   token_portais: {f['booking_token']}")
    pi = d.get("price_insights") or {}
    if pi:
        faixa = pi.get("typical_price_range") or [None, None]
        nivel = {"low": "BARATO", "typical": "NORMAL", "high": "CARO"}.get(pi.get("price_level"), pi.get("price_level"))
        print(f"Termômetro do Google: preço {nivel}; o normal nessa rota é de {brl(faixa[0])} a {brl(faixa[1])}.")
    link = d.get("search_metadata", {}).get("google_flights_url")
    if link:
        print("Ver no Google Voos: " + link)


def cmd_voo(a):
    d = chamar(base_voo(a))
    mostrar_voos(d, a, "IDA" if a.volta else "SÓ IDA")


def cmd_volta(a):
    p = base_voo(a)
    p["departure_token"] = a.token
    d = chamar(p)
    mostrar_voos(d, a, "VOLTA (preço total ida+volta)")


def cmd_portais(a):
    p = base_voo(a)
    p["booking_token"] = a.token
    d = chamar(p)
    opcoes = []
    for o in d.get("booking_options", []):
        t = o.get("together") or o.get("departing") or {}
        opcoes.append((t.get("price") or 10**9, t.get("book_with", "?"), t.get("option_title", "")))
    opcoes.sort()
    print("== O MESMO VOO EM CADA SITE (mais barato primeiro) ==")
    for preco, site, obs in opcoes:
        print(f"- {brl(preco if preco < 10**9 else None)} | {site}" + (f" | {obs}" if obs else ""))
    link = d.get("search_metadata", {}).get("google_flights_url")
    if link:
        print("Comprar pelo Google Voos (abre o site escolhido): " + link)


def base_hotel(a):
    return {
        "engine": "google_hotels",
        "q": a.onde,
        "check_in_date": a.entrada,
        "check_out_date": a.saida,
        "adults": a.adultos,
        "children": a.criancas or None,
        "currency": "BRL",
        "hl": "pt-br",
        "gl": "br",
        "sort_by": 3,
        "rating": a.nota,
        "hotel_class": None if a.temporada else a.estrelas,
        "vacation_rentals": "true" if a.temporada else None,
    }


def cmd_hotel(a):
    d = chamar(base_hotel(a))
    props = d.get("properties", [])
    props.sort(key=lambda p: (p.get("total_rate") or {}).get("extracted_lowest") or 10**9)
    print("== " + ("CASA/APTO DE TEMPORADA" if a.temporada else "HOTEL") + " (mais barato primeiro, total do período) ==")
    for i, p in enumerate(props[: a.max], 1):
        tot = (p.get("total_rate") or {}).get("lowest", "?")
        noite = (p.get("rate_per_night") or {}).get("lowest", "?")
        nota = p.get("overall_rating")
        aval = p.get("reviews")
        cls = p.get("hotel_class") or p.get("type") or ""
        fontes = ", ".join(
            f"{x.get('source')} {(x.get('rate_per_night') or {}).get('lowest','')}" for x in (p.get("prices") or [])[:3]
        )
        print(
            f"{i}. {tot} no total ({noite}/noite) | {p.get('name')} | {cls} | nota {nota} ({aval} aval.)"
            + (f" | {fontes}" if fontes else "")
        )
        if p.get("link"):
            print(f"   site: {p['link']}")
        if p.get("property_token"):
            print(f"   token_hotel: {p['property_token']}")
    link = d.get("search_metadata", {}).get("google_hotels_url")
    if link:
        print("Ver no Google Hotéis: " + link)


def cmd_hotel_portais(a):
    p = base_hotel(a)
    p["property_token"] = a.token
    p.pop("sort_by", None)
    d = chamar(p)
    print(f"== {d.get('name','?')} EM CADA SITE (total do período) ==")
    linhas = []
    for x in (d.get("featured_prices") or []) + (d.get("prices") or []):
        tot = (x.get("total_rate") or {}).get("extracted_lowest")
        linhas.append((tot or 10**9, x.get("source", "?"), (x.get("total_rate") or {}).get("lowest", "?"), x.get("link", "")))
    vistos = set()
    for tot, fonte, txt, link in sorted(linhas):
        if fonte in vistos:
            continue
        vistos.add(fonte)
        print(f"- {txt} | {fonte}" + (f" | {link}" if link else ""))


def cmd_saldo(a):
    d = chamar({}, url="https://serpapi.com/account.json")
    print(f"Buscas que sobram este mês: {d.get('plan_searches_left')} de {d.get('searches_per_month')} ({d.get('plan_name')})")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("saldo")
    for nome in ("voo", "volta", "portais"):
        s = sub.add_parser(nome)
        s.add_argument("--de", required=True)
        s.add_argument("--para", required=True)
        s.add_argument("--ida", required=True)
        s.add_argument("--volta")
        s.add_argument("--adultos", type=int, default=1)
        s.add_argument("--criancas", type=int, default=0)
        s.add_argument("--classe", choices=CLASSES, default="economica")
        s.add_argument("--direto", action="store_true")
        s.add_argument("--max", type=int, default=8)
        if nome != "voo":
            s.add_argument("--token", required=True)
    for nome in ("hotel", "hotel-portais"):
        s = sub.add_parser(nome)
        s.add_argument("--onde", required=True)
        s.add_argument("--entrada", required=True)
        s.add_argument("--saida", required=True)
        s.add_argument("--adultos", type=int, default=2)
        s.add_argument("--criancas", type=int, default=0)
        s.add_argument("--estrelas", default=None, help="ex.: 3,4,5")
        s.add_argument("--nota", type=int, default=None, help="7=3,5+ 8=4,0+ 9=4,5+")
        s.add_argument("--temporada", action="store_true")
        s.add_argument("--max", type=int, default=8)
        if nome == "hotel-portais":
            s.add_argument("--token", required=True)
    a = ap.parse_args()
    {
        "saldo": cmd_saldo,
        "voo": cmd_voo,
        "volta": cmd_volta,
        "portais": cmd_portais,
        "hotel": cmd_hotel,
        "hotel-portais": cmd_hotel_portais,
    }[a.cmd](a)


if __name__ == "__main__":
    main()
