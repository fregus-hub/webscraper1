import os
from dotenv import load_dotenv
from IPython.display import Markdown, display
from openai import OpenAI
import requests
from bs4 import BeautifulSoup

#openai = OpenAI()


my_url = "https://en.wikipedia.org/wiki/Nihilism"
OLLAMA_BASE_URL = "http://localhost:11434/v1"
ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')

print("headers Defined")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}
class website:
    """
    A class that takes the URL of a webpage and pastes a summary and the title of the website. 
    """
    def __init__(self,url):
        self.url = url
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")
        self.title = soup.title.string if soup.title else "No title found"
        if soup.body:
            for irrelevant in soup.body(["script", "style", "img", "input"]):
                irrelevant.decompose()
                text = soup.body.get_text(separator="\n", strip=True)
        else:
            text = ""
        self.text = text
        response = ollama.chat.completions.create(model="llama3.2", messages=[{"role":"User", "Content":"Summarise the following webpage, and explain the over-arching concept :" + self.title + self.text}])
        self.summarise = response.choices[0].message.content

nihilism = website("https://en.wikipedia.org/wiki/Nihilism")
print(nihilism.title)
print('')
print(nihilism.summarise)
