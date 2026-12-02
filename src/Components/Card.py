from collections.abc import Callable
from html import escape
import re

from nicegui import ui

from src.Components.Modal import project_modal


def _split_title(title: str) -> tuple[str, str | None]:
    match = re.fullmatch(r"\s*(.*?)\s*\[(https?://[^\]]+)\]\s*", title)
    return match.groups() if match else (title, None)


def _project_title(name: str, url: str | None) -> str:
    if not url:
        return escape(name)

    return (
        f'<a href="{escape(url, quote=True)}" target="_blank" '
        f'rel="noreferrer">{escape(name)}</a>'
    )


def project_card(
    project: dict,
    active_index: int,
    total_projects: int,
    go_prev: Callable[[], None],
    go_next: Callable[[], None],
    frame_svg: str | None = None,
) -> None:
    name, url = _split_title(project["title"])
    modal = project_modal(project, name, url)
    open_modal = f"() => getElement({modal.id}).showModal()"

    with ui.element("div").classes("an-carousel-card an-reveal"):
        with ui.element("div").classes("an-carousel-grid"):
            with ui.element("div").classes("an-carousel-img-wrap").on(
                "click", js_handler=open_modal
            ):
                ui.image(project["img"])
                ui.html('<div class="an-carousel-fade-r"></div>')
                ui.html('<div class="an-carousel-fade-b"></div>')

            with ui.element("div").classes("an-carousel-text"):
                with ui.element("div").classes("an-tag-row"):
                    ui.label(project["tag"]).classes("an-tag")
                    ui.label(project["year"]).classes("an-year")

                ui.html(_project_title(name, url)).classes("an-proj-title")
                ui.label(project["desc"]).classes("an-proj-desc")

                with ui.element("div").classes("an-tech-row"):
                    for technology in project["tech"]:
                        ui.label(technology).classes("an-tech-chip")

                ui.button("Ver detalhes").props("flat").classes(
                    "an-modal-open"
                ).on("click", js_handler=open_modal)

                with ui.element("div").classes("an-carousel-nav"):
                    ui.label(f"{active_index + 1} / {total_projects}").classes(
                        "an-nav-count"
                    )
                    with ui.element("div").classes("an-nav-btns"):
                        ui.button("‹", on_click=go_prev).props("flat").classes(
                            "an-nav-btn"
                        )
                        ui.button("›", on_click=go_next).props("flat").classes(
                            "an-nav-btn"
                        )
