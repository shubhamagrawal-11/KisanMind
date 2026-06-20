import httpx


async def get_location(village_name: str) -> dict:
    """Convert village name to lat/lng using Nominatim (free, no API key)."""
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": f"{village_name}, Rajasthan, India",
        "format": "json",
        "limit": 1,
        "addressdetails": 1
    }
    headers = {"User-Agent": "RajasthanCropDiseaseApp/1.0 (dev-contact@rajasthancrops.org)"}

    fallback_data = {
        "latitude": 26.9124,
        "longitude": 75.7873,
        "district": "Jaipur",
        "display_name": f"{village_name}, Rajasthan",
        "found": False
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            results = response.json()

        if not results:
            return fallback_data

        result = results[0]
    except Exception as e:
        print(f"Warning: Geocoding lookup failed for '{village_name}' due to error: {e}. Using fallback location.")
        return fallback_data
    address = result.get("address", {})

    raw_district = (
        address.get("state_district")
        or address.get("district")
        or address.get("county")
        or "Jaipur"
    )


    district = (
        raw_district.replace(" District", "")
        .replace(" district", "")
        .replace(" Tehsil", "")
        .replace(" tehsil", "")
        .replace(" Taluk", "")
        .replace(" taluk", "")
        .strip()
    )

    return {
        "latitude": float(result["lat"]),
        "longitude": float(result["lon"]),
        "district": district,
        "display_name": result.get("display_name", village_name),
        "found": True
    }

