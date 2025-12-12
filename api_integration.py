import requests
import json
import argparse
import sys
from typing import Dict, List, Optional

# Configuration
API_BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10  # seconds

# In-memory cache
cache: Dict[str, List[Dict]] = {}

def fetch_data(endpoint: str) -> Optional[List[Dict]]:
    """
    Fetch data from the API endpoint with error handling.
    """
    url = f"{API_BASE_URL}/{endpoint}"
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        if not isinstance(data, list):
            raise ValueError("Invalid response format: Expected a list")
        # Validate each item has required fields
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Invalid item format: Expected a dictionary")
        return data
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again later.")
        return None
    except requests.exceptions.ConnectionError:
        print("Error: Network connection failed. Check your internet connection.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP {e.response.status_code} - {e.response.reason}")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON response from the API.")
        return None
    except ValueError as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

def load_data(endpoint: str) -> List[Dict]:
    """
    Load data from cache or fetch from API if not cached.
    """
    if endpoint not in cache:
        print(f"Fetching data from {endpoint}...")
        data = fetch_data(endpoint)
        if data is None:
            sys.exit(1)  # Exit if fetching failed
        cache[endpoint] = data
    return cache[endpoint]

def list_items(endpoint: str, filter_key: Optional[str] = None, filter_value: Optional[str] = None):
    """
    List items from the endpoint with optional filtering.
    """
    data = load_data(endpoint)
    if filter_key and filter_value:
        try:
            filtered_data = [item for item in data if str(item.get(filter_key, "")) == filter_value]
        except KeyError:
            print(f"Error: Filter key '{filter_key}' not found in data.")
            return
    else:
        filtered_data = data

    if not filtered_data:
        print("No items found matching the criteria.")
        return

    print(f"\n--- {endpoint.capitalize()} List ---")
    display_field = 'title' if endpoint == 'posts' else 'name'
    label = 'Title' if endpoint == 'posts' else 'Name'
    for item in filtered_data[:10]:  # Limit to first 10 for brevity
        value = item.get(display_field, 'N/A')
        if isinstance(value, str):
            value = value[:50]
        print(f"ID: {item.get('id', 'N/A')}, {label}: {value}...")

def show_detail(endpoint: str, item_id: int):
    """
    Show detailed view of a single item by ID.
    """
    data = load_data(endpoint)
    item = next((item for item in data if item.get('id') == item_id), None)
    if item is None:
        print(f"Error: Item with ID {item_id} not found.")
        return

    print(f"\n--- {endpoint.capitalize()} Detail (ID: {item_id}) ---")
    for key, value in item.items():
        print(f"{key}: {value}")

def main():
    parser = argparse.ArgumentParser(description="API Data Fetcher and Viewer")
    parser.add_argument("endpoint", choices=["posts", "users"], help="API endpoint to fetch data from")
    parser.add_argument("--list", action="store_true", help="List items")
    parser.add_argument("--filter", nargs=2, metavar=("KEY", "VALUE"), help="Filter items by key and value")
    parser.add_argument("--detail", type=int, metavar="ID", help="Show detailed view of item by ID")

    args = parser.parse_args()

    if args.list:
        list_items(args.endpoint, *args.filter if args.filter else [None, None])
    elif args.detail:
        show_detail(args.endpoint, args.detail)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
