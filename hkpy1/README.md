# CLI Contact Management System

A professional Command-Line Contact Management System built seamlessly natively in Python. This project simulates a simple yet robust Mini-CRM where users can store, filter, search, and manage their contacts directly from the terminal without configuring external databases.

## Key Features

- **Store & Manage Contacts**: Seamlessly Add, Update, and Delete contacts.
- **Built-in Safe Validation**: Safely validates user input interactively, guaranteeing well-formatted emails, valid phone numbers, and non-empty required fields natively without crashing.
- **Native Data Persistence**: Contacts are continuously saved to and loaded from a local `contacts.json` file on runtime.
- **Search & Filter**: Find contacts partially by Name, Phone, or Email. You can also filter contacts specifically by City or Company.
- **Pagination & Sorting**: Paginate through an indefinitely large list of contacts cleanly, sorting them alphabetically or chronologically (recent).
- **Import/Export Data**: Capable of reading and exporting the entire contact database easily to standard CSV files.

## Project Structure

The project avoids all external `pip` dependencies by structuring itself modularly utilizing Python's robust native standard library ecosystem:

- `models.py`: Defines the primary `Contact` data class, giving it native UUID bindings.
- `utils.py`: Extracts the regex logic that validates phone formats (`re` module) safely away from the CLI.
- `contact_manager.py`: Features the `ContactManager` class that holds standard CRUD data operations acting as our backend Database Controller. 
- `main.py`: The User-facing frontend CLI loop connecting interactive inputs with the Manager via formatted F-String logic.

## Getting Started

1. Make sure you have Python 3.8+ installed on your system.
2. Open your terminal in this project directory.
3. Start the application by running:

```bash
python main.py
```

## Usage Example

1. **Add**: Input `1` to **Add a Contact**. You will be prompted to enter a Name, Phone, Email, City, and Company. If an email doesn't feature an `@`, the system effortlessly captures it and requests you to re-type it.
2. **View**: Input `2` to **View All Contacts**. You will be presented with a cleanly partitioned UI table. You can use keys like `n` (next) or `p` (prev) to cycle between pages.
3. **Export**: Input `7` to **Export to CSV**. Hit Enter to give it the default name (`contacts.csv`), and presto, your directory instantly holds a backup version of your JSON database compatible with Microsoft Excel.
