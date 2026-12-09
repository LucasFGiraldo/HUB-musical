"""Avisos da tela: o pop-up de vidro no canto da tela de espera, com eventos do HUB e do servidor.

- "info": aviso comum. A tela mostra uma vez por alguns segundos; o servidor guarda por INFO_KEEP para uma
  tela que estava tocando música (ou reconectando) ainda ver depois.
- "warn": problema. Fica na tela até ser resolvido. Cada um tem uma chave (ex.: "spotify-net"); um "info"
  com a mesma chave resolve o problema e avisa que voltou.
"""

import itertools
import time

INFO_KEEP = 10 * 60
_seq = itertools.count(1)
_items: dict[str, dict] = {}


def active() -> list[dict]:
    """Avisos valendo agora, do mais novo para o mais antigo."""
    now = time.time()
    for key, n in list(_items.items()):
        if n["kind"] == "info" and now - n["at"] > INFO_KEEP:
            del _items[key]
    return sorted(_items.values(), key=lambda n: n["at"], reverse=True)


def _publish() -> None:
    from . import poller  # aqui dentro: o poller também usa este módulo
    poller.publish("notices", active())


def push(source: str, title: str, body: str = "", kind: str = "info", key: str | None = None) -> None:
    if kind == "warn":
        key = key or f"warn-{next(_seq)}"
        old = _items.get(key)
        if old and old["title"] == title and old["body"] == body:
            return  # o mesmo problema de novo (ex.: o laço tentando outra vez): nada muda na tela
    else:
        if key and key in _items:
            del _items[key]  # o problema com essa chave foi resolvido
        key = f"info-{next(_seq)}"
    _items[key] = {"id": f"{key}-{next(_seq)}", "source": source, "title": title, "body": body,
                   "kind": kind, "at": time.time()}
    _publish()


def resolve(key: str, source: str | None = None, title: str | None = None, body: str = "") -> None:
    """Tira o problema da tela; com título, avisa que voltou (só se o problema estava valendo)."""
    if key not in _items:
        return
    if title:
        push(source or "", title, body, "info", key)
    else:
        del _items[key]
        _publish()
