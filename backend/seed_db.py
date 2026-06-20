import os
from datetime import datetime, timedelta
from PIL import Image, ImageDraw
from app.core.database import SessionLocal, init_db
from app.models.farmer import Farmer
from app.models.analysis import Analysis

def create_dummy_images():
    """Create dummy images for the seeded crop analyses."""
    os.makedirs("uploads", exist_ok=True)
    images_to_create = {
        "uploads/seed_wheat_rust.jpg": (139, 69, 19),    # Brownish for rust
        "uploads/seed_tomato_blight.jpg": (85, 107, 47), # Dark olive green
        "uploads/seed_chana_wilt.jpg": (210, 180, 140),  # Sandy brown
        "uploads/seed_healthy_mustard.jpg": (255, 223, 0) # Mustard yellow
    }
    
    for path, color in images_to_create.items():
        if not os.path.exists(path):
            img = Image.new("RGB", (400, 300), color=color)
            draw = ImageDraw.Draw(img)
            # Add some label text onto the image
            draw.text((10, 10), os.path.basename(path), fill=(255, 255, 255))
            img.save(path)
            print(f"Created placeholder image: {path}")

def seed():
    print("Initializing database...")
    init_db()
    
    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(Farmer).count() > 0:
            print("Database already contains data. Skipping seeding.")
            return

        print("Seeding database...")
        create_dummy_images()
        
        # 1. Farmers
        farmers = [
            Farmer(name="रामनिवास चौधरी (Ramniwas)", village="Laxmangarh", phone="9876543210"),
            Farmer(name="हरिप्रसाद गुर्जर (Hari)", village="Chomu", phone="9414012345"),
            Farmer(name="मुकेश कुमार सैन (Mukesh)", village="Neem Ka Thana", phone="9602456789"),
            Farmer(name="गोपाल सिंह (Gopal)", village="Bass", phone="9928123456")
        ]
        
        for f in farmers:
            db.add(f)
        db.flush() # Populate IDs

        # 2. Analyses
        analyses = [
            Analysis(
                farmer_id=farmers[0].id,
                image_path="uploads/seed_wheat_rust.jpg",
                crop_name="Wheat (गेंहू)",
                crop_name_en="Wheat",
                crop_name_hi="गेंहू",
                disease_name="Brown Rust (भूरा रतुआ)",
                disease_name_en="Brown Rust",
                disease_name_hi="भूरा रतुआ",
                confidence_score=0.92,
                symptoms="पत्तियों पर छोटे, गोल और भूरे रंग के धब्बे (पस्ट्यूल) बन जाते हैं, जो तांबे के रंग के पाउडर जैसे दिखते हैं।",
                symptoms_en="Small water-soaked brown rust spots (pustules) on leaves that look like copper powder.",
                symptoms_hi="पत्तियों पर छोटे, गोल और भूरे रंग के धब्बे (पस्ट्यूल) बन जाते हैं, जो तांबे के रंग के पाउडर जैसे दिखते हैं।",
                treatment="टेबुकोनाज़ोल (Tebuconazole 250 EC) या प्रोपिकोनाज़ोल (Propiconazole 25 EC) का छिड़काव करें।",
                treatment_en="Spray Propiconazole or Tebuconazole fungicide.",
                treatment_hi="टेबुकोनाज़ोल (Tebuconazole 250 EC) या प्रोपिकोनाज़ोल (Propiconazole 25 EC) का छिड़काव करें।",
                dosage="प्रोपिकोनाज़ोल 25 EC @ 200 मिलीलीटर प्रति एकड़ को 200 लीटर पानी में मिलाकर छिड़काव करें।",
                dosage_en="Propiconazole 25 EC @ 200 ml per acre in 200 liters of water.",
                dosage_hi="प्रोपिकोनाज़ोल 25 EC @ 200 मिलीलीटर प्रति एकड़ को 200 लीटर पानी में मिलाकर छिड़काव करें।",
                prevention="प्रतिरोधी किस्मों (जैसे HD 2967, HD 3086) का उपयोग करें और समय पर बुवाई करें। नाइट्रोजन की संतुलित मात्रा का प्रयोग करें।",
                prevention_en="Use rust-resistant crop varieties and sow timely. Apply balanced nitrogen.",
                prevention_hi="प्रतिरोधी किस्मों (जैसे HD 2967, HD 3086) का उपयोग करें और समय पर बुवाई करें। नाइट्रोजन की संतुलित मात्रा का प्रयोग करें।",
                estimated_cost="₹450 - ₹600 प्रति एकड़",
                estimated_cost_en="Rs. 450 - 600 per acre",
                estimated_cost_hi="₹450 - ₹600 प्रति एकड़",
                village="Laxmangarh",
                district="Sikar",
                latitude=27.7250,
                longitude=75.0250,
                temperature=28.5,
                humidity=65.0,
                rainfall=0.0,
                weather_advice="मौसम शुष्क रहने की संभावना है। सुबह या शाम के समय कवकनाशी का छिड़काव करें। तेज हवा में छिड़काव न करें।",
                market_price="2275",
                mandi_name="Sikar Mandi",
                hindi_recommendation="रामनिवास जी, आपकी गेंहू की फसल में 'भूरा रतुआ' (Brown Rust) रोग के लक्षण पाए गए हैं। इससे बचाव के लिए प्रोपिकोनाज़ोल 25 EC (Propiconazole) कवकनाशी की 200 मिली मात्रा को 200 लीटर पानी में मिलाकर प्रति एकड़ छिड़काव करें। सकर मंडी में गेंहू का भाव लगभग ₹2275/क्विंटल चल रहा है।",
                english_recommendation="Ramniwas ji, your wheat crop shows symptoms of Brown Rust. To prevent this, spray 200 ml of Propiconazole 25 EC fungicide mixed in 200 liters of water per acre. The current wheat rate in Sikar Mandi is around ₹2275/quintal.",
                created_at=datetime.utcnow() - timedelta(days=3)
            ),
            Analysis(
                farmer_id=farmers[1].id,
                image_path="uploads/seed_tomato_blight.jpg",
                crop_name="Tomato (टमाटर)",
                crop_name_en="Tomato",
                crop_name_hi="टमाटर",
                disease_name="Early Blight (अगेती झुलसा)",
                disease_name_en="Early Blight",
                disease_name_hi="अगेती झुलसा",
                confidence_score=0.88,
                symptoms="पत्तियों पर गहरे भूरे रंग के छल्लेदार (Target-board) धब्बे बनते हैं। फल डंठल के पास से काले होकर सड़ने लगते हैं।",
                symptoms_en="Dark brown circular spots with concentric rings (target-board appearance) on leaves. Fruit rot near stem.",
                symptoms_hi="पत्तियों पर गहरे भूरे रंग के छल्लेदार (Target-board) धब्बे बनते हैं। फल डंठल के पास से काले होकर सड़ने लगते हैं।",
                treatment="मैनकोज़ेब (Mancozeb 75% WP) या कॉपर ऑक्सीक्लोराइड (Copper Oxychloride 50% WP) का छिड़काव करें।",
                treatment_en="Spray Mancozeb or Copper Oxychloride fungicide.",
                treatment_hi="मैनकोज़ेब (Mancozeb 75% WP) या कॉपर ऑक्सीक्लोराइड (Copper Oxychloride 50% WP) का छिड़काव करें।",
                dosage="मैनकोज़ेब @ 600 ग्राम प्रति एकड़ को 200 लीटर पानी में मिलाकर 10 दिन के अंतराल पर 2 बार स्प्रे करें।",
                dosage_en="Mancozeb @ 600g per acre in 200 liters of water. Spray twice with a 10-day gap.",
                dosage_hi="मैनकोज़ेब @ 600 ग्राम प्रति एकड़ को 200 लीटर पानी में मिलाकर 10 दिन के अंतराल पर 2 बार स्प्रे करें।",
                prevention="फसल चक्र अपनाएं, ग्रसित पौधों के अवशेषों को जला दें, तथा जल निकासी की समुचित व्यवस्था रखें।",
                prevention_en="Practice crop rotation, destroy crop residue, and maintain proper field drainage.",
                prevention_hi="फसल चक्र अपनाएं, ग्रसित पौधों के अवशेषों को जला दें, तथा जल निकासी की समुचित व्यवस्था रखें।",
                estimated_cost="₹300 - ₹450 प्रति एकड़",
                estimated_cost_en="Rs. 300 - 450 per acre",
                estimated_cost_hi="₹300 - ₹450 प्रति एकड़",
                village="Chomu",
                district="Jaipur",
                latitude=27.1680,
                longitude=75.7220,
                temperature=32.0,
                humidity=78.0,
                rainfall=5.4,
                weather_advice="हल्की बारिश की संभावना है। वर्षा रुकने के तुरंत बाद कवकनाशी का छिड़काव करें ताकि बीमारी आगे न फैले।",
                market_price="1800",
                mandi_name="Chomu Mandi",
                hindi_recommendation="हरिप्रसाद जी, आपके टमाटर में 'अगेती झुलसा' (Early Blight) रोग है। इसके नियंत्रण के लिए वर्षा रुकने के बाद मैनकोज़ेब 75% WP की 600 ग्राम मात्रा प्रति एकड़ छिड़कें। चोमू मंडी में टमाटर का भाव ₹1800/क्विंटल है।",
                english_recommendation="Hariprasad ji, your tomato crop is affected by Early Blight. Control it by spraying 600g of Mancozeb 75% WP per acre after rainfall stops. The tomato rate in Chomu Mandi is ₹1800/quintal.",
                created_at=datetime.utcnow() - timedelta(days=1, hours=5)
            ),
            Analysis(
                farmer_id=farmers[2].id,
                image_path="uploads/seed_chana_wilt.jpg",
                crop_name="Gram/Chickpea (चना)",
                crop_name_en="Gram/Chickpea",
                crop_name_hi="चना",
                disease_name="Fusarium Wilt (उकठा रोग)",
                disease_name_en="Fusarium Wilt",
                disease_name_hi="उकठा रोग",
                confidence_score=0.85,
                symptoms="पौधे पीले पड़कर सूखने लगते हैं। मुख्य जड़ को बीच से काटने पर अंदर की नलिकाएं काली या भूरी दिखाई देती हैं।",
                symptoms_en="Plants turn yellow and dry. Splitting the main root shows black/brown vascular discolouration.",
                symptoms_hi="पौधे पीले पड़कर सूखने लगते हैं। मुख्य जड़ को बीच से काटने पर अंदर की नलिकाएं काली या भूरी दिखाई देती हैं।",
                treatment="यह मिट्टी जनित रोग है। खड़ी फसल में ट्राइकोडर्मा विरिडी (Trichoderma viride) का प्रयोग सिंचाई के पानी के साथ करें।",
                treatment_en="Soil-borne disease. Apply Trichoderma viride with irrigation.",
                treatment_hi="यह मिट्टी जनित रोग है। खड़ी फसल में ट्राइकोडर्मा विरिडी (Trichoderma viride) का प्रयोग सिंचाई के पानी के साथ करें।",
                dosage="ट्राइकोडर्मा विरिडी @ 2 किलोग्राम प्रति एकड़ को 100 किलोग्राम सड़ी हुई गोबर की खाद में मिलाकर मिट्टी में मिलाएं।",
                dosage_en="Mix Trichoderma viride @ 2kg/acre with 100kg of well-rotted farmyard manure and apply to soil.",
                dosage_hi="ट्राइकोडर्मा विरिडी @ 2 किलोग्राम प्रति एकड़ को 100 किलोग्राम सड़ी हुई गोबर की खाद में मिलाकर मिट्टी में मिलाएं।",
                prevention="बीजोपचार अत्यंत आवश्यक है (कार्बेंडाजिम + थिरम @ 2-3 ग्राम प्रति किलोग्राम बीज)। 3-4 साल का फसल चक्र अपनाएं।",
                prevention_en="Treat seeds with Carbendazim+Thiram @ 2-3g/kg seed. Follow a 3-4 year crop rotation.",
                prevention_hi="बीजोपचार अत्यंत आवश्यक है (कार्बेंडाजिम + थिरम @ 2-3 ग्राम प्रति किलोग्राम बीज)। 3-4 साल का फसल चक्र अपनाएं।",
                estimated_cost="₹200 - ₹350 प्रति एकड़",
                estimated_cost_en="Rs. 200 - 350 per acre",
                estimated_cost_hi="₹200 - ₹350 प्रति एकड़",
                village="Neem Ka Thana",
                district="Sikar",
                latitude=27.7410,
                longitude=75.7870,
                temperature=26.0,
                humidity=45.0,
                rainfall=0.0,
                weather_advice="मौसम ठंडा और अनुकूल है। नमी बनाए रखने के लिए आवश्यकतानुसार हल्की सिंचाई करें।",
                market_price="5400",
                mandi_name="Neem Ka Thana Mandi",
                hindi_recommendation="मुकेश जी, आपके चने की फसल में 'उकठा रोग' (Fusarium Wilt) के लक्षण हैं। चूंकि यह मिट्टी से फैलता है, इसलिए अगली बार बुवाई से पहले कार्बेन्डाजिम से बीजोपचार अवश्य करें। वर्तमान में प्रभावित पौधों के पास ट्राइकोडर्मा विरिडी को गोबर खाद में मिलाकर दें। मंडी भाव ₹5400/क्विंटल है।",
                english_recommendation="Mukesh ji, your gram crop has symptoms of Fusarium Wilt. Since it spreads through soil, always treat seeds with Carbendazim before sowing next time. Currently, apply Trichoderma viride mixed with cow dung manure. Mandi rate is ₹5400/quintal.",
                created_at=datetime.utcnow() - timedelta(hours=8)
            ),
            Analysis(
                farmer_id=farmers[3].id,
                image_path="uploads/seed_healthy_mustard.jpg",
                crop_name="Mustard (सरसों)",
                crop_name_en="Mustard",
                crop_name_hi="सरसों",
                disease_name="Healthy Crop (स्वस्थ फसल)",
                disease_name_en="Healthy Crop",
                disease_name_hi="स्वस्थ फसल",
                confidence_score=0.98,
                symptoms="पौधा पूर्ण रूप से स्वस्थ और हरा-भरा है। पत्तियां साफ हैं और कोई बीमारी नहीं दिख रही है।",
                symptoms_en="The crop is fully healthy and green. Leaves are clear with no signs of disease.",
                symptoms_hi="पौधा पूर्ण रूप से स्वस्थ और हरा-भरा है। पत्तियां साफ हैं और कोई बीमारी नहीं दिख रही है।",
                treatment="किसी कवकनाशी या कीटनाशक के छिड़काव की आवश्यकता नहीं है।",
                treatment_en="No fungicide or pesticide spray is required.",
                treatment_hi="किसी कवकनाशी या कीटनाशक के छिड़काव की आवश्यकता नहीं है।",
                dosage="N/A",
                dosage_en="N/A",
                dosage_hi="N/A",
                prevention="खेत की निगरानी जारी रखें, नियमित अंतराल पर सिंचाई करें और खरपतवारों को निकालते रहें।",
                prevention_en="Continue field monitoring, irrigate at regular intervals, and keep field weed-free.",
                prevention_hi="खेत की निगरानी जारी रखें, नियमित अंतराल पर सिंचाई करें और खरपतवारों को निकालते रहें।",
                estimated_cost="₹0",
                estimated_cost_en="Rs. 0",
                estimated_cost_hi="₹0",
                village="Bass",
                district="Jaipur",
                latitude=26.8900,
                longitude=76.0500,
                temperature=24.5,
                humidity=50.0,
                rainfall=0.0,
                weather_advice="मौसम सरसों की फसल के लिए बिलकुल अनुकूल है। किसी विशेष छिड़काव की जरूरत नहीं है।",
                market_price="5650",
                mandi_name="Jaipur Mandi",
                hindi_recommendation="गोपाल जी, आपकी सरसों की फसल पूरी तरह से स्वस्थ और रोगमुक्त है। इस अच्छे स्वास्थ्य को बनाए रखने के लिए संतुलित सिंचाई और खरपतवार नियंत्रण जारी रखें। जयपुर मंडी में सरसों का भाव लगभग ₹5650/क्विंटल है।",
                english_recommendation="Gopal ji, your mustard crop is healthy and disease-free. To maintain this, continue balanced irrigation and weed control. The mustard price in Jaipur Mandi is around ₹5650/quintal.",
                created_at=datetime.utcnow() - timedelta(minutes=45)
            )
        ]

        for a in analyses:
            db.add(a)
            
        db.commit()
        print("Successfully seeded database with 4 farmers and 4 analyses!")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
