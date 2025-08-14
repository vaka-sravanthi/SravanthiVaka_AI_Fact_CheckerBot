from google.ai import generativelanguage_v1beta as genai
API_KEY = "your_api_key"

def main():
    client = genai.ServicesClient(client_options={"api_key": API_KEY})

    print("Available models and supported methods:\n")
    models = client.list_models()
    for m in models:
        print(f"Model Name: {m.name}")
        print(f"Supported Methods: {m.supported_methods}")
        print("-" * 50)

if __name__ == "__main__":
    main()
