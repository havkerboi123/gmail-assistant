from klavis import Klavis
from klavis.types import McpServerName
import os
from dotenv import load_dotenv
import webbrowser

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
klavis_api_key = os.getenv("KLAVIS_API_KEY")  


klavis_client = Klavis(api_key=klavis_api_key)

response = klavis_client.mcp_server.create_strata_server(
    servers=[McpServerName.GMAIL],
    user_id="user123"
)

if response.oauth_urls:
    for server_name, oauth_url in response.oauth_urls.items():
        webbrowser.open(oauth_url)
        print(f"Or please open this URL to complete {server_name} OAuth authorization: {oauth_url}")