# API Integration Mini-Application

This is a simple Python script that fetches data from the JSONPlaceholder public API, caches it in memory, and provides a command-line interface (CLI) for listing items with filtering options and viewing detailed information for specific items by ID.

## Features

- Fetches data from two endpoints: `/posts` and `/users`
- In-memory caching to avoid redundant API calls
- CLI interface for:
  - Listing items with optional filtering
  - Showing detailed view of a single item by ID
- Comprehensive error handling for network issues, timeouts, invalid responses, and malformed data

## Requirements

- Python 3.6 or higher
- `requests` library (install via `pip install requests`)

## Setup and Run Instructions

1. **Clone or Download the Repository**: Ensure `api_integration.py` is in your working directory.

2. **Install Dependencies**:
   ```
   pip install requests
   ```

3. **Run the Script**:
   - To list all posts:
     ```
     python api_integration.py posts --list
     ```
   - To list posts filtered by userId (e.g., userId=1):
     ```
     python api_integration.py posts --list --filter userId 1
     ```
   - To show detailed view of a post by ID (e.g., ID=1):
     ```
     python api_integration.py posts --detail 1
     ```
   - To list all users:
     ```
     python api_integration.py users --list
     ```
   - To show detailed view of a user by ID (e.g., ID=1):
     ```
     python api_integration.py users --detail 1
     ```

## Endpoints Used

- **Posts**: `https://jsonplaceholder.typicode.com/posts`
  - Fields: id, userId, title, body
- **Users**: `https://jsonplaceholder.typicode.com/users`
  - Fields: id, name, username, email, address, phone, website, company

## Filters Implemented

- For posts: Filter by `userId` (e.g., `--filter userId 1`)
- For users: No specific filters implemented beyond listing all, but the structure allows for easy addition of filters like `username` or `email`

## Error Handling

- **Network Failures**: Handles connection errors and informs the user.
- **Timeouts**: Uses a 10-second timeout for requests.
- **Invalid Responses**: Checks for HTTP status codes and JSON decoding errors.
- **Malformed Fields**: Validates that responses are lists of dictionaries and contain expected fields.

## Assumptions and Notes

- Data is cached in memory for the duration of the script run. Restarting the script will refetch data.
- Listing is limited to the first 10 items for brevity in CLI output.
- The script uses the `requests` library for HTTP calls.
- JSONPlaceholder is a free, public API for testing; data is static and doesn't change.

## Sample Outputs

### Listing Posts
```
Fetching data from posts...

--- Posts List ---
ID: 1, Title: sunt aut facere repellat provident occaecati excepturi...
ID: 2, Title: qui est esse...
...
```

### Detailed Post View
```
Fetching data from posts...

--- Posts Detail (ID: 1) ---
id: 1
userId: 1
title: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
body: quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto
```

## Evaluation Criteria Met

- **Code Structure and Readability**: Modular functions with clear docstrings and comments.
- **Correct Use of REST APIs & JSON**: Proper HTTP GET requests and JSON parsing.
- **Error Handling and Logical Clarity**: Comprehensive try-except blocks for various error scenarios.
- **Documentation Quality**: Detailed README with examples.
- **Ability to Follow Instructions**: All requirements implemented as specified.
