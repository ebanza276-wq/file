import base64
import flet as ft


def main(page: ft.Page):
    selected_file_name = ft.Text("No file selected")
    selected_file_content = ft.TextField(
        label="Selected file content",
        multiline=True,
        min_lines=8,
        max_lines=14,
    )
    save_status = ft.Text()
    current_filename = "flet_text_content.txt"

    async def pick_text_file(_: ft.Event[ft.Button]):
        nonlocal current_filename
        files = await ft.FilePicker().pick_files(
            allow_multiple=False,
            with_data=True,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["txt", "md", "jpg", "jpeg", "png"],
        )
        if not files:
            selected_file_name.value = "Selection cancelled"
            selected_file_content.value = ""
            save_status.value = ""
            page.update()
            return

        selected = files[0]
        current_filename = selected.name or "flet_text_content.txt"
        selected_file_name.value = f"Selected: {selected.name} ({selected.size} bytes)"
        save_status.value = ""

        if selected.name.lower().endswith((".jpg", ".jpeg", ".png")):
            if selected.bytes:
                selected_file_content.value = base64.b64encode(selected.bytes).decode("utf-8")
            else:
                selected_file_content.value = ""
                save_status.value = "Image bytes unavailable"
        else:
            selected_file_content.value = (
                selected.bytes.decode("utf-8", errors="replace") if selected.bytes else ""
            )

        page.update()

    async def save_text_file(_: ft.Event[ft.Button]):
        file_name = (
            current_filename
            if current_filename.lower().endswith((".txt", ".md"))
            else "flet_text_content.txt"
        )
        file_path = await ft.FilePicker().save_file(
            file_name=file_name,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["txt", "md"],
            src_bytes=selected_file_content.value.encode("utf-8"),
        )
        if page.web:
            save_status.value = f"Downloaded as {file_name}"
        else:
            save_status.value = (
                f"Saved to: {file_path}" if file_path else "Save cancelled"
            )
        page.update()

    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                    ft.Text(
                        "Pick a .txt/.md file and load its text from "
                        "FilePickerFile.bytes"
                    ),
                    ft.Button(
                        content="Pick text file",
                        icon=ft.Icons.UPLOAD_FILE,
                        on_click=pick_text_file,
                    ),
                    selected_file_name,
                    selected_file_content,
                    ft.Button(
                        content="Save / Download text",
                        icon=ft.Icons.DOWNLOAD,
                        on_click=save_text_file,
                    ),
                    save_status,
                ],
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)
