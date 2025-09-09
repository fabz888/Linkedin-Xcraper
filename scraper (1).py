#!/usr/bin/env python3

import requests
import json
import re

def get_linkedin_profile_data_via_api(profile_url, api_key):
    # Extract linkId from the profile_url
    match = re.search(r'linkedin\.com/in/([^/]+)', profile_url)
    if not match:
        print(f"Invalid LinkedIn profile URL: {profile_url}")
        return None
    link_id = match.group(1)

    url = "https://api.scrapingdog.com/linkedin"
    params = {
        "api_key": api_key,
        "type": "profile",
        "linkId": link_id
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred while scraping {profile_url}: {e}")
        return None

if __name__ == "__main__":
    api_key = "68b684e443832b13382cb94c"
    
    profile_urls = [
        "https://www.linkedin.com/in/satyanadella/",
        "https://www.linkedin.com/in/billgates/",
        "https://www.linkedin.com/in/jeffweiner08/" # Example of another public profile
    ]

    all_profiles_data = []

    if api_key == "YOUR_SCRAPINGDOG_API_KEY":
        print("Please replace 'YOUR_SCRAPINGDOG_API_KEY' with your actual API key from Scrapingdog.")
    else:
        for url in profile_urls:
            print(f"Scraping: {url}")
            data = get_linkedin_profile_data_via_api(url, api_key)
            if data:
                all_profiles_data.append(data)
            else:
                print(f"Skipping {url} due to an error.")
        
        print(json.dumps(all_profiles_data, indent=4))


