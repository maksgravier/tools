from pathlib import Path
script_path = Path(__file__).resolve()
folder = script_path.parent
for file in folder.iterdir():
    if file.is_file() and file != script_path and " " in file.name:
        new_name = file.name.replace(" ", "_")
        new_path = file.with_name(new_name)
        if not new_path.exists():
            print(f"Renaming: '{file.name}' -> '{new_name}'")
            file.rename(new_path)
        else:
            print(f"Skipped '{file.name}': '{new_name}' already exists.")