# JSON — Python Learning Notes

## 1. What is JSON?

- JSON stands for **JavaScript Object Notation**.
- It is a language-independent format used to store and exchange data between applications.
- Commonly used in APIs for communication between client and server.
- JSON stores information in key-value pairs.

Example:
```json
{
    "name": "Shivam",
    "semester": 6,
    "cgpa": 9,
    "is_student": true
}
```

## 2. JSON Data Types

JSON supports six main data types:

| Type | Example |
|---|---|
| String | `"Shivam"` |
| Number | `20`, `3.14` |
| Boolean | `true`, `false` |
| Null | `null` |
| Array | `[10, 20, 30]` |
| Object | `{"name": "Shivam"}` |

## 3. JSON vs Python Dictionary

JSON objects look similar to Python dictionaries, but there are some differences.

| JSON | Python |
|---|---|
| `true` | `True` |
| `false` | `False` |
| `null` | `None` |
| Double-quoted keys | Keys can use different hashable types |
| Array `[]` | List `[]` |
| Object `{}` | Dictionary `{}` |

## 4. Python's json Module

Python provides a built-in module called `json`.

```python
import json
```

No separate installation is required.

## 5. Serialization: Python → JSON

Serialization means converting a Python object into JSON representation.

### `json.dumps()`

Converts a Python object into a JSON-formatted string.

```python
student = {
    "name": "Shivam",
    "semester": 6,
    "cgpa": 9
}

json_data = json.dumps(student, indent=4)

print(json_data)
print(type(json_data))  # <class 'str'>
```

- `dumps` = dump string.
- `indent=4` makes the JSON output readable and properly formatted.

## 6. Deserialization: JSON → Python

Deserialization means converting JSON data into a Python object.

### `json.loads()`

Converts a JSON string into a Python object.

```python
python_data = json.loads(json_data)

print(python_data)
print(type(python_data))  # <class 'dict'>
```

The resulting dictionary can be accessed and modified normally.

```python
print(python_data["name"])

python_data["cgpa"] = 9.5
python_data["skills"] = ["C++", "Python", "DSA"]
```

## 7. Reading and Writing JSON Files

There are four important functions:

| Function | Purpose |
|---|---|
| `json.dumps()` | Python object → JSON string |
| `json.loads()` | JSON string → Python object |
| `json.dump()` | Python object → JSON file |
| `json.load()` | JSON file → Python object |

### Reading a JSON file

```python
import json

with open("student.json", "r") as f:
    python_data = json.load(f)

print(python_data["name"])
print(python_data["cgpa"])
```

### Writing to a JSON file

```python
with open("student.json", "w") as f:
    json.dump(python_data, f, indent=4)
```

**Important:** `"w"` mode overwrites the existing file contents.

## 8. Modifying JSON Data

After reading JSON using `json.load()`, we get a normal Python dictionary.

```python
python_data["cgpa"] = 9.5
python_data["skills"].append("FastAPI")
```

Save the modified dictionary using `json.dump()`.

## 9. Iterating Through Dictionaries

### Iterating through keys

```python
for key in python_data:
    print(key, python_data[key])
```

### Iterating through key-value pairs

```python
for key, value in python_data.items():
    print(key, value)
```

- `.items()` returns a dictionary view of key-value pairs.
- Each pair can be unpacked into `key` and `value`.

## 10. Exception Handling with JSON Files

Use `try-except` to handle errors instead of allowing unexpected failures to terminate the program.

### FileNotFoundError

Occurs when the requested file does not exist.

```python
try:
    with open("student.json", "r") as f:
        data = json.load(f)

except FileNotFoundError:
    print("File does not exist!")
```

### json.JSONDecodeError

Occurs when a file exists but contains invalid JSON.

```python
try:
    with open("student.json", "r") as f:
        data = json.load(f)

except FileNotFoundError:
    print("File not found!")

except json.JSONDecodeError:
    print("Invalid JSON format!")
```

## 11. Important Concepts to Remember

- JSON is a data exchange format.
- A JSON string and a Python dictionary are different things.
- `dumps` and `loads` work with strings.
- `dump` and `load` work with files.
- `json.load()` returns Python objects, usually dictionaries or lists depending on the JSON structure.
- Once converted into Python objects, JSON data can be manipulated using normal Python operations.
- JSON is widely used in REST APIs to exchange information.

## 12. Quick Revision

```python
import json

# Python dictionary
data = {"name": "Shivam", "cgpa": 9}

# Dictionary → JSON string
s = json.dumps(data, indent=4)

# JSON string → Dictionary
d = json.loads(s)

# Dictionary → JSON file
with open("data.json", "w") as f:
    json.dump(d, f, indent=4)

# JSON file → Dictionary
with open("data.json", "r") as f:
    d = json.load(f)
```