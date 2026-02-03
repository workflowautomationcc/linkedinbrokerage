import os
import json
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

# If modifying these scopes, delete the file google_oauth_token.json.
SCOPES = [
    'https://www.googleapis.com/auth/forms.responses.readonly',
    'https://www.googleapis.com/auth/documents.readonly',
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive.readonly'
]

CLIENT_SECRET_FILE = 'runtime/secrets/google_oauth_client.json'
TOKEN_FILE = 'runtime/secrets/google_oauth_token.json'

def authenticate():
    creds = None
    # The file google_oauth_token.json stores the user's access and refresh tokens
    if os.path.exists(TOKEN_FILE):
        try:
            creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
        except Exception as e:
            print(f"Error loading token: {e}")
            creds = None

    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Note: The client secrets file should be of type 'web' or 'installed' (Desktop)
            # If it's 'web', InstalledAppFlow can still work if redirected to localhost.
            flow = InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRET_FILE, SCOPES)
            
            # Use a fixed port so we can register it in the Google Cloud Console
            creds = flow.run_local_server(port=8080)

        # Save the credentials for the next run
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    
    print(f"Authentication successful. Token saved to {TOKEN_FILE}")

if __name__ == '__main__':
    authenticate()
