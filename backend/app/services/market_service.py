import httpx
from datetime import datetime



FALLBACK_PRICES = {
    "wheat": {"price": "2150-2250", "unit": "₹/quintal", "mandi": "Jaipur Mandi"},
    "rice": {"price": "2100-2300", "unit": "₹/quintal", "mandi": "Kota Mandi"},
    "maize": {"price": "1800-1950", "unit": "₹/quintal", "mandi": "Ajmer Mandi"},
    "mustard": {"price": "5200-5500", "unit": "₹/quintal", "mandi": "Bharatpur Mandi"},
    "soybean": {"price": "4200-4500", "unit": "₹/quintal", "mandi": "Kota Mandi"},
    "cotton": {"price": "6500-7000", "unit": "₹/quintal", "mandi": "Jodhpur Mandi"},
    "gram": {"price": "5000-5400", "unit": "₹/quintal", "mandi": "Bikaner Mandi"},
    "barley": {"price": "1600-1750", "unit": "₹/quintal", "mandi": "Jaipur Mandi"},
    "default": {"price": "2000-2500", "unit": "₹/quintal", "mandi": "Nearest Mandi"},
}


DISTRICT_MANDI = {
    "Jaipur": "Muhana Mandi, Jaipur",
    "Jodhpur": "Jodhpur Mandi",
    "Kota": "Kota Mandi",
    "Ajmer": "Ajmer Mandi",
    "Bikaner": "Bikaner Mandi",
    "Udaipur": "Udaipur Mandi",
    "Bharatpur": "Bharatpur Mandi",
    "Alwar": "Alwar Mandi",
    "Sikar": "Sikar Mandi",
    "Nagaur": "Nagaur Mandi",
    "Ganganagar": "Sri Ganganagar Mandi",
    "Sri Ganganagar": "Sri Ganganagar Mandi",
    "Hanumangarh": "Hanumangarh Mandi",
    "Churu": "Churu Mandi",
    "Jhunjhunu": "Jhunjhunu Mandi",
    "Baran": "Baran Mandi",
    "Bundi": "Bundi Mandi",
    "Jhalawar": "Jhalawar Mandi",
    "Sawai Madhopur": "Sawai Madhopur Mandi",
    "Karauli": "Karauli Mandi",
    "Dholpur": "Dholpur Mandi",
    "Dausa": "Dausa Mandi",
    "Tonk": "Tonk Mandi",
    "Bhilwara": "Bhilwara Mandi",
    "Chittorgarh": "Chittorgarh Mandi",
    "Rajsamand": "Rajsamand Mandi",
    "Pratapgarh": "Pratapgarh Mandi",
    "Dungarpur": "Dungarpur Mandi",
    "Banswara": "Banswara Mandi",
    "Pali": "Pali Mandi",
    "Sirohi": "Sirohi Mandi",
    "Jalore": "Jalore Mandi",
    "Barmer": "Barmer Mandi",
    "Jaisalmer": "Jaisalmer Mandi",
}



async def get_market_price(crop_name: str, district: str = "Jaipur") -> dict:
    """Fetch market price from data.gov.in or use fallback."""
    try:
        price_data = await _fetch_from_data_gov(crop_name, district)
        if price_data:
            return price_data
    except Exception:
        pass


    crop_lower = crop_name.lower() if crop_name else "default"
    price_info = FALLBACK_PRICES.get(crop_lower, FALLBACK_PRICES["default"])
    mandi = DISTRICT_MANDI.get(district, price_info["mandi"])

    return {
        "crop": crop_name,
        "price": price_info["price"],
        "unit": price_info["unit"],
        "mandi_name": mandi,
        "date": datetime.now().strftime("%d-%m-%Y"),
        "source": "fallback"
    }


async def _fetch_from_data_gov(crop_name: str, district: str) -> dict | None:
    """Try fetching from data.gov.in Agmarknet API."""


    url = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
    params = {
        "api-key": "579b464db66ec23bdd000001cdd3946e44ce4aad38d07994e560b0c",
        "format": "json",
        "limit": 5,
        "filters[state]": "Rajasthan",
        "filters[district]": district,
        "filters[commodity]": crop_name.capitalize() if crop_name else "Wheat",
    }

    async with httpx.AsyncClient(timeout=8) as client:
        response = await client.get(url, params=params)
        if response.status_code != 200:
            return None
        data = response.json()

    records = data.get("records", [])
    if not records:
        return None

    record = records[0]
    mandi = DISTRICT_MANDI.get(district, record.get("market", "Local Mandi"))

    return {
        "crop": record.get("commodity", crop_name),
        "price": f"{record.get('min_price', 'N/A')}-{record.get('max_price', 'N/A')}",
        "unit": "₹/quintal",
        "mandi_name": mandi,
        "date": record.get("arrival_date", datetime.now().strftime("%d-%m-%Y")),
        "source": "data.gov.in"
    }
