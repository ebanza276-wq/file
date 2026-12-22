
import flet as ft
import base64


def main(page: ft.Page):
    page.title = "FilePicker - Texte et Images"
    page.padding = 20
    page.theme_mode = ft.ThemeMode.LIGHT

    # Éléments de l'interface
    selected_file_name = ft.Text(
        "Aucun fichier sélectionné",
        size=14,
        color=ft.Colors.GREY_700,
    )

    selected_file_content = ft.TextField(
        label="Contenu du fichier texte",
        multiline=True,
        min_lines=8,
        max_lines=14,
        expand=True,
    )

    image_preview = ft.Image(
        src="",
        visible=False,
        height=250,
        fit=ft.BoxFit.CONTAIN,
    )

    save_status = ft.Text(color=ft.Colors.GREEN_700)

    # Conteneur pour afficher le texte ou l'image
    preview_container = ft.Container(
        content=selected_file_content,
        expand=True,
    )

    # Sélection du fichier
    async def pick_file(e):
        files = await ft.FilePicker().pick_files(
            allow_multiple=False,
            with_data=True,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=[
                "txt",
                "md",
                "jpg",
                "jpeg",
                "png",
            ],
        )

        if not files:
            selected_file_name.value = "Sélection annulée"
            save_status.value = ""
            page.update()
            return

        selected = files[0]

        selected_file_name.value = (
            f"Fichier : {selected.name} ({selected.size} bytes)"
        )

        save_status.value = ""

        # Vérifier si le fichier est une image
        if selected.name.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):

            if selected.bytes:

                image_base64 = base64.b64encode(
                    selected.bytes
                ).decode("utf-8")

                image_preview.src = image_base64
                image_preview.visible = True

                preview_container.content = image_preview

            else:
                image_preview.visible = False
                preview_container.content = ft.Text(
                    "Les données de l'image sont indisponibles."
                )

        # Sinon, afficher le contenu texte
        else:

            image_preview.visible = False

            text_content = (
                selected.bytes.decode(
                    "utf-8",
                    errors="replace"
                )
                if selected.bytes
                else ""
            )

            selected_file_content.value = text_content

            preview_container.content = selected_file_content

        page.update()

    # Enregistrement du fichier texte
    async def save_text_file(e):

        if not selected_file_content.value:
            save_status.value = "Aucun contenu texte à enregistrer."
            page.update()
            return

        file_name = "flet_text_content.txt"

        file_path = await ft.FilePicker().save_file(
            file_name=file_name,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["txt"],
            src_bytes=selected_file_content.value.encode("utf-8"),
        )

        if page.web:
            save_status.value = f"Téléchargement : {file_name}"
        else:
            save_status.value = (
                f"Enregistré : {file_path}"
                if file_path
                else "Enregistrement annulé"
            )

        page.update()

    # Interface
    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "Gestionnaire de fichiers",
                        size=25,
                        weight=ft.FontWeight.BOLD,
                    ),

                    ft.Text(
                        "Sélectionnez un fichier texte ou une image.",
                        color=ft.Colors.GREY_700,
                    ),

                    ft.Button(
                        content="Sélectionner un fichier",
                        icon=ft.Icons.UPLOAD_FILE,
                        on_click=pick_file,
                    ),

                    selected_file_name,

                    ft.Divider(),

                    ft.Container(
                        content=preview_container,
                        padding=15,
                        border=ft.Border.all(
                            1,
                            ft.Colors.GREY_300,
                        ),
                        border_radius=10,
                        expand=True,
                    ),

                    ft.Button(
                        content="Enregistrer / Télécharger le texte",
                        icon=ft.Icons.DOWNLOAD,
                        on_click=save_text_file,
                    ),

                    save_status,
                ],
                expand=True,
                spacing=15,
            ),
            expand=True,
        )
    )


if __name__ == "__main__":
    ft.run(main)
