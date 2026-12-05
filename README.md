A lightweight project inspired by MOney trasfer applications, built with Python. The goal is to gradually develop a multi-feature application while practicing Python programming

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

### 5. Transfer Storage and History
The fifth feature saves every successful transfer in a database and shows them on a history page, newest first. Transfers can also be viewed in the Django admin panel.

**Concepts Practiced:**
- Django models and migrations
- Working with a database through the ORM
- Decimal fields for money
- Looping through data in templates
- The Django admin panel


### 6. User Accounts
The sixth feature adds sign-up, login and logout. Pages require a logged-in user, and each transfer is linked to the user who made it, so everyone sees only their own history.

**Concepts Practiced:**
- Authentication with Django's built-in user system
- Foreign keys between models
- Protecting views with decorators
- Filtering data by the current user
- Forms and CSRF protection

### 7. Wallets and Balances
The seventh feature gives each user a wallet per currency. Users can top up a balance with test money and convert between their own wallets, using the existing fee calculator and exchange rates. Conversions are atomic, so a failed conversion never changes any balance.

**Concepts Practiced:**
- Database transactions and atomic operations
- Unique constraints and `get_or_create`
- Validating balances before moving money
- Decimal arithmetic for money
- Flash messages and redirect after POST
- Mocking external services in tests

### 8. Sending Money Between Users
The eighth feature lets a logged-in user send money from their wallet to another user by username. The sender's wallet is debited and the recipient's wallet is credited in one atomic operation, so a failed transfer never changes any balance. History shows both sent and received transfers.

**Concepts Practiced:**
- Atomic transactions across two users' data
- Validation and custom error messages
- Ownership checks (the sender always comes from the logged-in user)
- Complex queries with `Q` objects
- Multiple foreign keys to the same model (`related_name`)
- Testing success and failure cases


