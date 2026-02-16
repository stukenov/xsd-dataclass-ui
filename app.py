from streamlit import (number_input,
                       code,
                       text_input,
                       selectbox,
                       checkbox,
                       header,
                       warning,
                       title)
import os
import importlib.util
import inspect
import dataclasses
from typing import get_type_hints
import json

GENERATED_DIR = "generated"


def import_module_from_file(file_path):
    module_name = os.path.splitext(os.path.basename(file_path))[0]
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if not spec or not spec.loader:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_dataclasses(module):
    classes = []
    for name, obj in inspect.getmembers(module, inspect.isclass):
        if dataclasses.is_dataclass(obj) and obj.__module__ == module.__name__:
            classes.append(obj)
    return classes


def render_dataclass_form(cls):
    header(f'{cls.__name__}')
    values = {}
    hints = get_type_hints(cls)
    for field in dataclasses.fields(cls):
        field_type = hints.get(field.name, str)
        default = field.default if field.default is not dataclasses.MISSING else None

        if field_type == int:
            values[field.name] = number_input(field.name, value=default or 0)
        elif field_type == float:
            values[field.name] = number_input(field.name, value=default or 0.0, format="%.2f")
        elif field_type == bool:
            values[field.name] = checkbox(field.name, value=default or False)
        else:
            values[field.name] = text_input(field.name, value=default or "")

    code(json.dumps(values, indent=2))


def main():
    title('📦 Auto-generated UI from Dataclasses')

    py_files = [f for f in os.listdir(GENERATED_DIR) if f.endswith(".py")]
    all_classes = []

    for file in py_files:
        module = import_module_from_file(os.path.join(GENERATED_DIR, file))
        if module:
            classes = load_dataclasses(module)
            all_classes.extend(classes)

    if not all_classes:
        warning("No dataclass models in folder generated/")
        return

    selected_class = selectbox("Select model", all_classes, format_func=lambda cls: cls.__name__)
    render_dataclass_form(selected_class)


if __name__ == "__main__":
    main()
