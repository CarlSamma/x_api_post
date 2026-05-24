import json
import os
import sys
import webbrowser

from dotenv import load_dotenv
import tweepy

load_dotenv()

CLIENT_ID = os.getenv("X_CLIENT_ID")
CLIENT_SECRET = os.getenv("X_CLIENT_SECRET")

# This must match EXACTLY what you put in the X Developer Portal for the Callback URI
REDIRECT_URI = "http://localhost"


def main():
    if not CLIENT_ID or not CLIENT_SECRET:
        print("Error: X_CLIENT_ID and X_CLIENT_SECRET must be set in your environment.")
        print("Example (PowerShell):")
        print('  $env:X_CLIENT_ID="your_client_id"')
        print('  $env:X_CLIENT_SECRET="your_client_secret"')
        return

    # Allow localhost to use http instead of https for local development
    os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

    oauth2_user_handler = tweepy.OAuth2UserHandler(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=["tweet.read", "tweet.write", "users.read", "offline.access"]
    )

    print("=== X/Twitter OAuth 2.0 Authentication ===")
    print("1. Please open the following URL in your browser to authorize the app:")
    auth_url = oauth2_user_handler.get_authorization_url()
    print(auth_url)

    try:
        webbrowser.open(auth_url, new=2, autoraise=True)
    except Exception:
        pass

    print("\n2. After you authorize, you will be redirected to an empty page (or an error page) on localhost.")
    print("3. Copy the ENTIRE URL from your browser's address bar.")

    authorization_response = input("\nPaste the FULL URL here: ").strip()

    if not authorization_response:
        print("\n❌ No authorization response provided. Exiting.")
        return

    try:
        token_data = oauth2_user_handler.fetch_token(authorization_response)

        with open('x_token.json', 'w') as f:
            json.dump(token_data, f)

        print("\n✅ Authentication successful! Tokens saved to 'x_token.json'.")
        print("You can now use 'chatbot.py' to post tweets.")
    except Exception as e:
        print(f"\n❌ Authentication failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
