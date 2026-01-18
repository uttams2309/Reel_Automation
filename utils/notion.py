import requests
from notion_client import Client

def check_notion_connection(token):
    print("Checking Notion connection...")
    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }
    
    # Check token validity
    try:
        r = requests.get("https://api.notion.com/v1/users/me", headers=headers)
        if r.status_code != 200:
            print(f"Error: Notion token is invalid (Status {r.status_code})")
            return
            
        # Check accessible databases
        r = requests.post(
            "https://api.notion.com/v1/search", 
            headers=headers, 
            json={"filter": {"value": "database", "property": "object"}}
        )
        
        if r.status_code == 200:
            results = r.json().get("results", [])
            if not results:
                print("Warning: The integration has access to 0 databases.")
                print("Please add the integration to your target database via the 'Connections' menu.")
            else:
                print(f"Integration has access to {len(results)} database(s):")
                for db in results:
                    title_list = db.get("title", [])
                    title = title_list[0].get("text", {}).get("content", "Untitled") if title_list else "Untitled"
                    print(f"- {title} (ID: {db['id'].replace('-', '')})")
        else:
            print(f"Error checking databases: {r.text}")
    except Exception as e:
        print(f"Error checking Notion connection: {e}")

def save_to_notion(token, database_id, title, url, summary, caption, tags):
    print("Saving to Notion...")
    if not database_id or database_id == "YOUR_DATABASE_ID":
        print("Warning: Notion Database ID is not set. Skipping Notion upload.")
        return

    try:
        notion = Client(auth=token)
        # Combine summary and caption since 'Caption' property might not exist
        full_summary = f"{summary}\n\n---\nOriginal Caption:\n{caption}"
        
        notion.pages.create(
            parent={"database_id": database_id},
            properties={
                "Name": {"title": [{"text": {"content": title}}]},
                "URL": {"url": url},
                "Summary": {"rich_text": [{"text": {"content": full_summary[:1800]}}]},
                "Tags": {"rich_text": [{"text": {"content": ", ".join(tags)[:1800]}}]}
            }
        )
        print("Successfully saved to Notion!")
    except Exception as e:
        print(f"Error saving to Notion: {e}")
        if "Could not find database" in str(e):
            print("\nPOSSIBLE FIX:")
            print("1. Go to your Notion Database page.")
            print("2. Click '...' (top right) > 'Connections' > 'Add connections'.")
            print("3. Search for and add your integration (likely named 'Reel Clipper').")
            print("4. Try running the script again.")
