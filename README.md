# Wise-Lite

A lightweight project inspired by Wise, built with Python. The goal is to gradually develop a multi-feature application while practicing Python programming

## Implemented Features

### 1. Currency Converter
The first implemented feature allows users to convert a specified amount from one currency to another using exchange rates retrieved from an external API.

**Concepts Practiced:**
- Functions
- Dictionaries
- JSON
- APIs and HTTP requests
- Imports and modules
- Error handling and exceptions
- Unit testing

### 2. Fee Calculator
The second feature calculates the transfer fee for a given amount using a fixed fee plus a percentage of the amount.

**Concepts Practiced:**
- Default parameters
- Arithmetic and rounding
- Input validation
- Unit testing

### 3. Transfer Breakdown
The third feature combines the fee calculator and the currency converter. It deducts the fee from the amount first, converts the remainder, and returns a full breakdown of the transfer.

**Concepts Practiced:**
- Combining modules
- Returning dictionaries from functions
- Edge cases (amounts too small to cover the fee)
- Unit testing

### 4. Django Web App and Transfer Form
The fourth feature sets up the Django web framework and adds a web form where users enter an amount and two currencies. The app shows the full transfer breakdown on the page, or a clear error message if the input is invalid.

**Concepts Practiced:**
- Web frameworks and project structure
- Django projects and apps
- Settings and installed apps
- URLs, views and templates
- GET and POST requests
- Reusing existing Python modules inside a web app
- Managing dependencies with `requirements.txt`

*More features coming soon.*


