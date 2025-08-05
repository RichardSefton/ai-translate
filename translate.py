import requests
import json
import time

class Translate:
    def __init__(self, model_name='ai/smollm2'):
        self.base_url = "http://localhost:12434"
        self.tone = "normal"
        self.model_name = model_name
        self.headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }

    def set_tone(self, tone):
        self.tone = tone

    def translate(self, text, target_language):
        payload = {
            "model": self.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": f"You are a translator. You should translate from english to {target_language}. Your translations should have a {self.tone} tone."
                },
                {
                    "role": "user",
                    "content": text
                }
            ]
        }
        
        url = f"{self.base_url}/engines/llama.cpp/v1/chat/completions"
        
        start_time = time.time()
        
        try:
            # Try with a VERY long timeout (1 hour)
            response = requests.post(
                url, 
                json=payload, 
                headers=self.headers,
                timeout=(30, 3600),  # 30s connect, 1 hour read
                stream=False
            )
            
            elapsed = time.time() - start_time
            print(f"Request completed in {elapsed:.2f} seconds")
            print(f"Status code: {response.status_code}")
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error response: {response.text}")
                raise Exception(f"Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.ConnectTimeout:
            print("Connection timeout - could not connect to server")
            raise
        except requests.exceptions.ReadTimeout:
            print("Read timeout - server took too long to respond")
            raise
        except requests.exceptions.ConnectionError as e:
            print(f"Connection error: {e}")
            raise
        except Exception as e:
            print(f"Other error: {e}")
            raise

    def translate_list(self, text_list, target_language):
        translations = []
        for i, text in enumerate(text_list):
            print(f"\n--- Translating {i+1}/{len(text_list)} ---")
            translation = self.translate(text, target_language)
            translations.append(translation)
        return self.flatten(translations)
    
    def flatten(self, translations):
        flat_translations = []
        for t in translations:
            c = t['choices'][0]
            flat_translations.append(c['message']['content'])
        return flat_translations 