print("Program started") 
import requests
from requests.exceptions import (
    ConnectionError,
    Timeout,
    HTTPError,
    RequestException
)


def safe_api_request(url, timeout=5):
    """Make an API request with proper error handling."""
    try:
        response = requests.get(url, timeout=timeout)

        # Raise exception for bad status codes (4xx, 5xx)
        response.raise_for_status()

        return {"success": True, "data": response.json()}

    except ConnectionError:
        return {"success": False, "error": "Connection failed. Check your internet."}

    except Timeout:
        return {"success": False, "error": f"Request timed out after {timeout} seconds."}

    except HTTPError as e:
        return {"success": False, "error": f"HTTP Error: {e.response.status_code}"}

    except RequestException as e:
        return {"success": False, "error": f"Request failed: {str(e)}"}


def demo_error_handling():
    """Demonstrate different error scenarios."""
    print("=== Error Handling Demo ===\n")

    # Test 1: Successful request
    print("--- Test 1: Valid URL ---")
    result = safe_api_request("https://jsonplaceholder.typicode.com/posts/1")
    if result["success"]:
        print(f"Success! Got post: {result['data']['title'][:30]}...")
    else:
        print(f"Failed: {result['error']}")
