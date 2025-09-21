import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

SERVICE_ACCOUNT_FILE = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
FOLDER_ID = os.getenv("GOOGLE_DRIVE_FOLDER_ID")

def list_files_in_folder():
    # Authenticate using service account
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=["https://www.googleapis.com/auth/drive"]
    )
    service = build("drive", "v3", credentials=creds)

    # Query for files inside the folder
    query = f"'{FOLDER_ID}' in parents and trashed=false"
    results = service.files().list(q=query, fields="files(id, name, mimeType)").execute()
    items = results.get("files", [])

    if not items:
        print("No files found in the Google Drive folder.")
    else:
        print("Files in the folder:")
        for item in items:
            print(f"{item['name']} ({item['id']}) — {item['mimeType']}")

if __name__ == "__main__":
    if not SERVICE_ACCOUNT_FILE or not FOLDER_ID:
        print("Please set GOOGLE_SERVICE_ACCOUNT_FILE and GOOGLE_DRIVE_FOLDER_ID in your .env file.")
    else:
        list_files_in_folder()
