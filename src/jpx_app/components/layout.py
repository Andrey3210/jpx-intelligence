"""Shared presentation for JPX research pages."""

from html import escape
from pathlib import Path

import streamlit as st

STYLE = Path(__file__).resolve().parents[3] / "assets" / "corporate.css"


def navigation(pages: dict[str, str]) -> str:
    st.html(STYLE)
    with st.sidebar:
        st.html(
            '<div class="jpx-brand"><strong>JPX Intelligence</strong>'
            "<span>Grupo 5 · Minería de Datos</span></div>"
        )
        page = st.radio("Navegación", pages)
        st.divider()
        st.caption("Investigación histórica · Proyecto académico")
    return page


def masthead(title: str, description: str) -> None:
    st.html(
        '<header class="jpx-masthead">'
        '<div class="jpx-kicker">JPX INTELLIGENCE · INVESTIGACIÓN HISTÓRICA</div>'
        f"<h1>{escape(title)}</h1><p>{escape(description)}</p></header>"
    )


def context(*items: str) -> None:
    labels = "".join(f"<span>{escape(item)}</span>" for item in items)
    st.html(f'<div class="jpx-context">{labels}</div>')
