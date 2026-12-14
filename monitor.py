import os
import sys
import time
import random
import requests
from bs4 import BeautifulSoup
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# Replace these 4 placeholders with your actual ticket links
TARGET_URLS = [
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2ae8sf",
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2dnsfv",
    "https://liquicity.com/resale/?p=/resale/a49pr/2ab7ve/2dj889"
]

class TicketStatus(BaseModel):
    tickets_available: bool = Field(
        description="True ONLY if tickets for Liquicity Winter Festival 2027 are currently on sale or available to buy."
    )
    reason: str = Field(
        description="Brief one-sentence explanation of what the page currently says about ticket status."
    )

def fetch_page_text(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"
    }
    response = requests.get(url, headers=headers, timeout=15)
    
    if response.status_code == 429:
        print(f"Rate limited (HTTP 429) on {url}. Skipping this URL for now.")
        return ""
        
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript", "svg"]):
        tag.decompose()
        
    clean_text = " ".join(soup.get_text(separator=" ").split())
    return clean_text[:6000]

def check_all_urls():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(TicketStatus)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a strict ticket availability parser. Analyze the provided webpage text and determine if tickets are actually available to purchase right now."),
        ("human", "Webpage text:\n{text}")
    ])
    
    chain = prompt | structured_llm
    found_urls = []

    for url in TARGET_URLS:
        print(f"\nChecking {url}...")
        try:
            time.sleep(5)
            page_text = fetch_page_text(url)
            if not page_text:
                continue
                
            result = chain.invoke({"text": page_text})
            print(f"Available: {result.tickets_available} | Reason: {result.reason}")
            
            if result.tickets_available:
                found_urls.append(f"{url} ({result.reason})")
                
        except Exception as e:
            print(f"Error checking {url}: {e}")
            
        # Pause 2 to 5 seconds between sites to avoid looking like a burst scraper
        time.sleep(random.uniform(2, 5))

    if found_urls:
        print("\n=== TICKETS DETECTED! ===")
        for match in found_urls:
            print(f"-> {match}")
        # Exit with code 1 after checking all 4 sites so GitHub notifies your phone
        sys.exit(1)

if __name__ == "__main__":
    time.sleep(random.uniform(1, 4))
    check_all_urls()
  
