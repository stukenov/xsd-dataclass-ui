# XSD Dataclass UI Generator

A Python Streamlit application that auto-generates interactive UI forms from Python dataclasses and provides utilities for cleaning XSD file headers.

## Features

- **Auto-Generated UI**: Automatically creates Streamlit forms from Python dataclass definitions
- **XSD Header Cleaner**: Utility script to clean and validate XSD file headers
- **Type-Aware Forms**: Supports int, float, bool, and string types with appropriate UI widgets
- **Live Preview**: Shows JSON output of form values in real-time
- **Multi-Model Support**: Load and select from multiple dataclass models

## Requirements

- Python 3.7+
- Streamlit

## Installation

1. Clone the repository:
```bash
git clone https://github.com/stukenov/xsd-dataclass-ui.git
cd xsd-dataclass-ui
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `generated/` directory for your dataclass models:
```bash
mkdir generated
```

## Usage

### Streamlit UI Application

1. Place your Python files containing dataclass definitions in the `generated/` directory.

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. The app will:
   - Scan the `generated/` folder for Python files
   - Load all dataclass definitions
   - Present a dropdown to select a model
   - Auto-generate form fields based on the dataclass structure
   - Display JSON output of the form values

Example dataclass in `generated/my_model.py`:
```python
from dataclasses import dataclass

@dataclass
class User:
    name: str = ""
    age: int = 0
    email: str = ""
    is_active: bool = False
```

### XSD Header Cleaner

Clean XSD file headers to ensure they start with `<?xml` declaration:

```bash
python fix_xsd_headers.py /path/to/xsd/folder
```

The script will:
- Scan all `.xsd` files in the specified directory
- Remove empty lines and whitespace before the XML declaration
- Validate that files start with `<?xml`
- Report success or issues for each file

## Project Structure

```
.
├── app.py                  # Main Streamlit application
├── fix_xsd_headers.py      # XSD header cleaning utility
├── generated/              # Directory for dataclass models
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## How It Works

### app.py
1. Dynamically imports Python modules from the `generated/` directory
2. Identifies all dataclass definitions using `dataclasses.is_dataclass()`
3. Uses `get_type_hints()` to extract field types
4. Renders appropriate Streamlit widgets based on field types:
   - `int` → `number_input` (integer)
   - `float` → `number_input` (float)
   - `bool` → `checkbox`
   - `str` → `text_input`
5. Displays form values as formatted JSON

### fix_xsd_headers.py
1. Walks through directory tree finding `.xsd` files
2. Reads files and removes leading empty lines
3. Validates XML declaration format
4. Overwrites files with cleaned content

## Example

Create a dataclass model in `generated/product.py`:
```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str = ""
    price: float = 0.0
    quantity: int = 0
    in_stock: bool = True
```

Run the app:
```bash
streamlit run app.py
```

The UI will automatically generate:
- Text input for `name`
- Number input (float) for `price`
- Number input (integer) for `quantity`
- Checkbox for `in_stock`

## Use Cases

- **Schema Design**: Quickly prototype and test data models
- **Form Generation**: Auto-generate forms for configuration files
- **XSD Processing**: Clean and validate XSD schema files
- **Data Entry**: Create interactive UIs for structured data input
- **Prototyping**: Rapid UI development for Python dataclasses

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Copyright (c) 2025 Saken Tukenov

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.
