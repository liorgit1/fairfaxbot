import requests
import re

def fetch_donor_count():
    """
    Fetches the current donor count from Fairfax Cryobank.
    Returns the count as an int, or None if it fails.
    """
    base_url = "https://fairfaxcryobank.com/search/"
    search_url = base_url + "searchresults.aspx"
    
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Referer": search_url
    })
    
    try:
        print("  - Fetching search page...")
        res = session.get(search_url, timeout=30)
        res.raise_for_status()
        
        print("  - Parsing content...")
        content = res.text
        matches = [
            r'class="big">(\d+)</span>\s*Donors Total'
        ]
        
        for pattern in matches:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return int(match.group(1))
        
        # Fallback to counting items
        items = len(re.findall(r'class="donor-item"|class="sys-donor-item"', content))
        return items if items > 0 else None
                 
    except Exception as e:
        print(f"Error fetching donor count: {e}")
        return None
