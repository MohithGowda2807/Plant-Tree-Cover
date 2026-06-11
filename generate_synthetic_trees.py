import json
import random
import urllib.request
import os

LAT_MIN = 12.9220
LAT_MAX = 12.9255
LNG_MIN = 77.4980
LNG_MAX = 77.5020

SYNTHETIC_SPECIES = [
    {"plant": "Mango", "scientificName": "Mangifera indica", "benefits": ["High in Vitamin C & A", "Leaves used for diabetes management"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Sapindales", "family": "Anacardiaceae", "genus": "Mangifera", "species": "M. indica"}, "specialInfo": "Produces the 'king of fruits' and is highly revered in Indian culture."},
    {"plant": "Teak", "scientificName": "Tectona grandis", "benefits": ["Extremely durable timber", "Leaves used as natural dye"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Lamiaceae", "genus": "Tectona", "species": "T. grandis"}, "specialInfo": "Teak wood contains a very high natural oil and rubber content."},
    {"plant": "Coconut Palm", "scientificName": "Cocos nucifera", "benefits": ["Hydration", "Antioxidant properties"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Arecales", "family": "Arecaceae", "genus": "Cocos", "species": "C. nucifera"}, "specialInfo": "Every part of the coconut tree is useful, earning it the title 'Tree of Life'."},
    {"plant": "Banyan Tree", "scientificName": "Ficus benghalensis", "benefits": ["Bark is used to control cholesterol", "Dental health"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Rosales", "family": "Moraceae", "genus": "Ficus", "species": "F. benghalensis"}, "specialInfo": "The national tree of India, known for its massive aerial roots."},
    {"plant": "Neem", "scientificName": "Azadirachta indica", "benefits": ["Antifungal properties", "Dental health", "Pest repellent"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Sapindales", "family": "Meliaceae", "genus": "Azadirachta", "species": "A. indica"}, "specialInfo": "In India, Neem is known as the 'Village Pharmacy'."},
    {"plant": "Copper Pod", "scientificName": "Peltophorum pterocarpum", "benefits": ["Astringent properties", "Used for dysentery"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Peltophorum", "species": "P. pterocarpum"}, "specialInfo": "Widely planted as an ornamental tree for its stunning yellow flowers."},
    {"plant": "Silver Oak", "scientificName": "Grevillea robusta", "benefits": ["Provides excellent shade", "Timber used for furniture"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Proteales", "family": "Proteaceae", "genus": "Grevillea", "species": "G. robusta"}, "specialInfo": "Produces golden-orange flowers and fern-like foliage."},
    {"plant": "Gulmohar", "scientificName": "Delonix regia", "benefits": ["Leaves have antibacterial activity", "Bark is used for fever"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Delonix", "species": "D. regia"}, "specialInfo": "Known for its flamboyant red and orange flowers blooming in summer."},
    {"plant": "Kadam", "scientificName": "Neolamarckia cadamba", "benefits": ["Used for blood-related diseases", "Fever reducer"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Rubiaceae", "genus": "Neolamarckia", "species": "N. cadamba"}, "specialInfo": "Flowers are offered to deities in Hindu temples and signify the advent of monsoons."},
    {"plant": "Indian Beech", "scientificName": "Pongamia pinnata", "benefits": ["Oil used for skin diseases", "Biodiesel source"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Pongamia", "species": "P. pinnata"}, "specialInfo": "Highly resilient shade tree very common on Bangalore's streets."},
    {"plant": "Rain Tree", "scientificName": "Samanea saman", "benefits": ["Leaves used as a laxative", "Seeds chewed for sore throat"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Samanea", "species": "S. saman"}, "specialInfo": "Its massive umbrella canopy naturally folds its leaves during rainy weather and evenings."},
    {"plant": "Pride of India", "scientificName": "Lagerstroemia speciosa", "benefits": ["Used in herbal tea for diabetes management"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Lythraceae", "genus": "Lagerstroemia", "species": "L. speciosa"}, "specialInfo": "Spectacular pink to purple crinkly flowers cover the tree during the summer."},
    {"plant": "Tulsi", "scientificName": "Ocimum sanctum", "benefits": ["Adaptogen", "Immune system booster", "Relieves cough and cold"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Lamiaceae", "genus": "Ocimum", "species": "O. sanctum"}, "specialInfo": "Deeply revered in Hinduism, often planted in courtyard centers."},
    {"plant": "Aloe Vera", "scientificName": "Aloe barbadensis", "benefits": ["Soothes burns", "Improves digestive health", "Skin care"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Asparagales", "family": "Asphodelaceae", "genus": "Aloe", "species": "A. barbadensis"}, "specialInfo": "The gel inside the leaves contains over 75 active constituents including vitamins, enzymes, and minerals."},
    {"plant": "Insulin Plant", "scientificName": "Chamaecostus cuspidatus", "benefits": ["Anti-diabetic properties", "Lowers blood sugar levels"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Zingiberales", "family": "Costaceae", "genus": "Chamaecostus", "species": "C. cuspidatus"}, "specialInfo": "Consuming one leaf a day is a popular traditional remedy for diabetes management in India."},
    {"plant": "Ashwagandha", "scientificName": "Withania somnifera", "benefits": ["Reduces stress and anxiety", "Increases stamina", "Anti-inflammatory"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Solanales", "family": "Solanaceae", "genus": "Withania", "species": "W. somnifera"}, "specialInfo": "Known as 'Indian Ginseng', its roots smell like a horse, which is what its name literally means in Sanskrit."},
    {"plant": "Lemongrass", "scientificName": "Cymbopogon", "benefits": ["Digestive aid", "Fever reducer", "Natural mosquito repellent"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Poales", "family": "Poaceae", "genus": "Cymbopogon", "species": "C. citratus"}, "specialInfo": "Widely used in Asian cooking and herbal teas for its distinct citrus flavor."},
    {"plant": "Giloy", "scientificName": "Tinospora cordifolia", "benefits": ["Immunity booster", "Treats chronic fever", "Improves digestion"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Ranunculales", "family": "Menispermaceae", "genus": "Tinospora", "species": "T. cordifolia"}, "specialInfo": "A climbing shrub whose stem is heavily used in Ayurvedic medicine, especially during dengue outbreaks."},
    {"plant": "Sarpagandha", "scientificName": "Rauvolfia serpentina", "benefits": ["Lowers blood pressure", "Treats insomnia and anxiety"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Apocynaceae", "genus": "Rauvolfia", "species": "R. serpentina"}, "specialInfo": "Contains reserpine, the world's first modern anti-hypertensive drug."},
    {"plant": "Amla", "scientificName": "Phyllanthus emblica", "benefits": ["Extremely high Vitamin C", "Liver health", "Hair growth booster"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malpighiales", "family": "Phyllanthaceae", "genus": "Phyllanthus", "species": "P. emblica"}, "specialInfo": "A single Amla fruit has more Vitamin C than several oranges combined."},
    {"plant": "Bael", "scientificName": "Aegle marmelos", "benefits": ["Cures diarrhea", "Antimicrobial", "Balances blood sugar"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Sapindales", "family": "Rutaceae", "genus": "Aegle", "species": "A. marmelos"}, "specialInfo": "The trifoliate leaves are essential in the worship of Lord Shiva."},
    {"plant": "Jamun", "scientificName": "Syzygium cumini", "benefits": ["Controls blood sugar", "Treats digestive disorders"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Myrtaceae", "genus": "Syzygium", "species": "S. cumini"}, "specialInfo": "Jamun fruit is notoriously astringent and temporarily stains the tongue a deep purple color when eaten."},
    {"plant": "Mahua", "scientificName": "Madhuca longifolia", "benefits": ["Flowers used for bronchitis", "Bark used for rheumatism"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Ericales", "family": "Sapotaceae", "genus": "Madhuca", "species": "M. longifolia"}, "specialInfo": "A vital tree for indigenous tribes; the flowers are edible and fermented to make a traditional liquor."},
    {"plant": "Arjun Tree", "scientificName": "Terminalia arjuna", "benefits": ["Cardioprotective", "Bark decoction used for heart health"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Combretaceae", "genus": "Terminalia", "species": "T. arjuna"}, "specialInfo": "Its smooth, greyish-white peeling bark is its most distinctive and medicinally valuable feature."},
    {"plant": "Chiku", "scientificName": "Manilkara zapota", "benefits": ["Rich in dietary fiber", "Vitamins A and C"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Ericales", "family": "Sapotaceae", "genus": "Manilkara", "species": "M. zapota"}, "specialInfo": "The tree produces chicle, a natural latex that was the original base for chewing gum."},
    {"plant": "Bougainvillea", "scientificName": "Bougainvillea glabra", "benefits": ["Ornamental landscaping", "Air quality improvement"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Caryophyllales", "family": "Nyctaginaceae", "genus": "Bougainvillea", "species": "B. glabra"}, "specialInfo": "The brilliant colors are actually modified leaves called bracts, not the flowers themselves."},
    {"plant": "Ixora", "scientificName": "Ixora coccinea", "benefits": ["Used for dysentery and ulcers in Ayurveda"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Rubiaceae", "genus": "Ixora", "species": "I. coccinea"}, "specialInfo": "Often associated with Hindu worship and used in traditional garlands."},
    {"plant": "Croton", "scientificName": "Codiaeum variegatum", "benefits": ["Visual stimulation", "Landscape diversity"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malpighiales", "family": "Euphorbiaceae", "genus": "Codiaeum", "species": "C. variegatum"}, "specialInfo": "Croton colors change based on light intensity; full sun brings out deep reds and oranges."},
    {"plant": "Golden Dewdrop", "scientificName": "Duranta erecta", "benefits": ["Ornamental hedge", "Attracts butterflies and bees"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Verbenaceae", "genus": "Duranta", "species": "D. erecta"}, "specialInfo": "Features beautiful purple flowers and toxic golden-yellow berries."},
    {"plant": "Hibiscus", "scientificName": "Hibiscus rosa-sinensis", "benefits": ["Lowers blood pressure", "Hair care properties"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malvales", "family": "Malvaceae", "genus": "Hibiscus", "species": "H. rosa-sinensis"}, "specialInfo": "The national flower of Malaysia, highly revered for its medicinal teas."},
    {"plant": "Frangipani", "scientificName": "Plumeria rubra", "benefits": ["Relieves inflammation", "Essential oils for relaxation"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Apocynaceae", "genus": "Plumeria", "species": "P. rubra"}, "specialInfo": "Flowers are highly fragrant at night to attract sphinx moths for pollination."},
    {"plant": "Bermuda Grass", "scientificName": "Cynodon dactylon", "benefits": ["Juice used for bleeding disorders", "Rich in minerals"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Poales", "family": "Poaceae", "genus": "Cynodon", "species": "C. dactylon"}, "specialInfo": "Used across primary open lawns to manage surface water runoff."},
    {"plant": "Bamboo Grass", "scientificName": "Bambusa vulgaris", "benefits": ["Reduces soil erosion", "Leaves used for digestive issues"], "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Poales", "family": "Poaceae", "genus": "Bambusa", "species": "B. vulgaris"}, "specialInfo": "Planted strategically near boundary walls to act as natural sound barriers against traffic."}
]

IMG_DIR = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\public\images\trees"
os.makedirs(IMG_DIR, exist_ok=True)

# Fetch images from Wikipedia API
for species in SYNTHETIC_SPECIES:
    sci_name = species["scientificName"]
    title = sci_name.replace(" ", "_")
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{title}"
    
    img_filename = f"synth_{title.lower()}.jpg"
    dest_path = os.path.join(IMG_DIR, img_filename)
    
    if not os.path.exists(dest_path):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read())
                img_url = data.get('thumbnail', {}).get('source')
                
                # Try getting the original image if available
                if data.get('originalimage'):
                    img_url = data['originalimage'].get('source', img_url)

                if img_url:
                    img_req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(img_req) as img_resp:
                        with open(dest_path, 'wb') as f:
                            f.write(img_resp.read())
                    species["image"] = f"/images/trees/{img_filename}"
                    print(f"Downloaded image for {sci_name}")
                else:
                    species["image"] = "/images/placeholder.png"
                    print(f"No image found for {sci_name}")
        except Exception as e:
            print(f"Failed to fetch {sci_name}: {e}")
            species["image"] = "/images/placeholder.png"
    else:
        species["image"] = f"/images/trees/{img_filename}"

synthetic_data = []

# Generate exactly 150 instances
for _ in range(150):
    species = random.choice(SYNTHETIC_SPECIES)
    lat = random.uniform(LAT_MIN, LAT_MAX)
    lng = random.uniform(LNG_MIN, LNG_MAX)
    
    synthetic_data.append({
        "plant": species["plant"],
        "latitude": lat,
        "longitude": lng,
        "count": 1,
        "is_synthetic": True,
        "synthetic_info": species
    })

output_path = r'c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover\synthetic_trees.json'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump({"data": synthetic_data}, f, indent=4)

print("Generated synthetic_trees.json successfully.")
