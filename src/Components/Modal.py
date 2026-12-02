from nicegui import ui

from src.Fragments.Modal_Svg import modal_decoration


def project_modal(project: dict, name: str, url: str | None) -> ui.element:
    """Cria a modal temática do projeto e devolve o <dialog> para ser aberto."""
    theme = project["theme"]
    dialog = ui.element("dialog").classes(f"an-modal an-modal--{theme}")
    dialog.props["aria-label"] = name
    close = f"() => getElement({dialog.id}).close()"
    # Clique fora do painel (no próprio <dialog>) também fecha.
    dialog.on(
        "click",
        js_handler=f"(e) => {{ if (e.target === e.currentTarget) getElement({dialog.id}).close(); }}",
    )

    with dialog, ui.element("article").classes("an-modal-panel"):
        ui.html(modal_decoration(theme), sanitize=False).classes("an-modal-decor").props(
            "aria-hidden=true"
        )
        with ui.element("button").classes("an-modal-close").props(
            "type=button aria-label=Fechar"
        ).on("click", js_handler=close):
            ui.html("×", tag="span")

        with ui.element("header").classes("an-modal-head"):
            ui.label(project["tag"]).classes("an-modal-tag")
            ui.label(name).classes("an-modal-title")
            ui.label(project["year"]).classes("an-modal-year")

        with ui.element("figure").classes("an-modal-media"):
            ui.image(project.get("img_card", project["img"])).props["alt"] = name

        with ui.element("div").classes("an-modal-info"):
            ui.label(project["desc"]).classes("an-modal-desc")
            with ui.element("ul").classes("an-modal-tech"):
                for technology in project["tech"]:
                    with ui.element("li"):
                        ui.html(technology, tag="span")

        with ui.element("div").classes("an-modal-foot"):
            if url:
                link = ui.link("Ver repositório", url, new_tab=True)
                link.classes("an-modal-link").props("rel=noreferrer")

    return dialog
