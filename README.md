# Question Record Module

A typed and tested Python module for creating and validating structured multiple-choice question records.

## Features

- Object-oriented programming
- Python type hints
- Exception handling
- Automated data validation with Pydantic
- Unit testing with Pytest
- JSON serialization

## Installation

`python -m pip install -r requirements.txt`

## Usage

`python main.py`

## Run Tests

`python -m pytest -v`

## Validation Rules

- Question ID must be positive.
- Question text cannot be empty.
- At least two options are required.
- The answer must exist among the available options.

## Applications

- Quiz applications
- AI question generation systems
- Educational platforms
- Backend data validation

## Author

Aditya DS