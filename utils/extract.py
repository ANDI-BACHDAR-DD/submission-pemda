import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_main(url, start_page=1):
    products = []
    
    try:
        # Loop through pages 1 to 50
        for page in range(start_page, 51):
            current_url = url if page == 1 else f"{url}/page{page}"
            print(f"Scraping {current_url}...")
            
            response = requests.get(current_url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find all product containers
            product_containers = soup.find_all('div', class_='product-details')

            for container in product_containers:
                try:
                    # Title
                    title_tag = container.find('h3', class_='product-title')
                    title = title_tag.text.strip() if title_tag else "Unknown Product"
                    
                    # Price
                    price_tag = container.find('span', class_='price')
                    price = price_tag.text.strip() if price_tag else "Price Unavailable"
                    
                    # Other details are in p tags
                    p_tags = container.find_all('p')
                    
                    rating = "Not Rated"
                    colors = "0"
                    size = "Unknown"
                    gender = "Unknown"
                    
                    for p in p_tags:
                        text = p.text.strip()
                        if "Rating:" in text:
                            rating = text.replace("Rating:", "").strip()
                        elif "Colors" in text:
                            colors = text
                        elif "Size:" in text:
                            size = text
                        elif "Gender:" in text:
                            gender = text

                    products.append({
                        "Title": title,
                        "Price": price,
                        "Rating": rating,
                        "Colors": colors,
                        "Size": size,
                        "Gender": gender,
                        "Timestamp": datetime.utcnow().isoformat()
                    })
                    
                except Exception as e:
                    print(f"Error parsing product: {e}")
                    continue
                    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching website: {e}")
        return []
    except Exception as e:
        print(f"An error occurred during scraping: {e}")
        return []

    return products

def extract_data():
    base_url = "https://fashion-studio.dicoding.dev"
    return scrape_main(base_url)
