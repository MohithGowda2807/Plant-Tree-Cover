import os
import json

NEW_ENTRIES = {
    'Peltophorum pterocarpum\n(copperpod)': {
        "scientificName": "Peltophorum pterocarpum",
        "benefits": ["Astringent", "Used for dysentery"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Peltophorum", "species": "P. pterocarpum"},
        "specialInfo": "Also known as yellow poinciana, widely planted as an ornamental tree."
    },
    'Jacaranda tree(acaranda mimosifolia)': {
        "scientificName": "Jacaranda mimosifolia",
        "benefits": ["Antimicrobial properties", "Used in traditional medicine for wounds"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Bignoniaceae", "genus": "Jacaranda", "species": "J. mimosifolia"},
        "specialInfo": "Known for its spectacular purple-blue flowering display."
    },
    'Pandanus amaryllifolius (pandan leaf)': {
        "scientificName": "Pandanus amaryllifolius",
        "benefits": ["Reduces fever", "Natural insect repellent"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Pandanales", "family": "Pandanaceae", "genus": "Pandanus", "species": "P. amaryllifolius"},
        "specialInfo": "Often called the 'Vanilla of the East'."
    },
    'Hibiscus  arnottianus': {
        "scientificName": "Hibiscus arnottianus",
        "benefits": ["Ornamental value"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malvales", "family": "Malvaceae", "genus": "Hibiscus", "species": "H. arnottianus"},
        "specialInfo": "Native to Hawaii, its flowers have a delicate fragrance unlike most hibiscus."
    },
    'Jackfruit tree (Artocarpus heterophyllus)': {
        "scientificName": "Artocarpus heterophyllus",
        "benefits": ["Rich in vitamins", "Root extract used for asthma"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Rosales", "family": "Moraceae", "genus": "Artocarpus", "species": "A. heterophyllus"},
        "specialInfo": "Produces the largest tree-borne fruit in the world."
    },
    'Coconut tree': {
        "scientificName": "Cocos nucifera",
        "benefits": ["Hydration", "Antioxidant properties"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Arecales", "family": "Arecaceae", "genus": "Cocos", "species": "C. nucifera"},
        "specialInfo": "Every part of the coconut tree is useful, earning it the title 'Tree of Life'."
    },
    'Firecracker plant (Russelia equisetiformis)': {
        "scientificName": "Russelia equisetiformis",
        "benefits": ["Anti-inflammatory"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Plantaginaceae", "genus": "Russelia", "species": "R. equisetiformis"},
        "specialInfo": "Excellent for attracting hummingbirds and butterflies."
    },
    'Jatropha curcas:(physics nut)': {
        "scientificName": "Jatropha curcas",
        "benefits": ["Biodiesel production", "Wound healing (latex)"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malpighiales", "family": "Euphorbiaceae", "genus": "Jatropha", "species": "J. curcas"},
        "specialInfo": "The seeds contain a highly toxic protein called curcin."
    },
    'Yellow bells tree(Tecoma stans)': {
        "scientificName": "Tecoma stans",
        "benefits": ["Used to treat diabetes in traditional medicine"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Bignoniaceae", "genus": "Tecoma", "species": "T. stans"},
        "specialInfo": "The official flower of the United States Virgin Islands."
    },
    'periwinkle(Catharanthus)': {
        "scientificName": "Catharanthus roseus",
        "benefits": ["Source of cancer-fighting alkaloids (vincristine and vinblastine)"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Apocynaceae", "genus": "Catharanthus", "species": "C. roseus"},
        "specialInfo": "Highly toxic if consumed, but crucial in modern chemotherapy."
    },
    'Vibrant red lxora plant(Jungle Geranium)': {
        "scientificName": "Ixora coccinea",
        "benefits": ["Used for dysentery and ulcers in Ayurveda"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Rubiaceae", "genus": "Ixora", "species": "I. coccinea"},
        "specialInfo": "Often associated with Hindu worship and used in traditional garlands."
    },
    'heartleaf philodendron': {
        "scientificName": "Philodendron hederaceum",
        "benefits": ["Improves indoor air quality"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Alismatales", "family": "Araceae", "genus": "Philodendron", "species": "P. hederaceum"},
        "specialInfo": "One of the most popular and easiest to grow house plants."
    },
    "Philodendron erubescens 'Red Emerald'": {
        "scientificName": "Philodendron erubescens",
        "benefits": ["Air purifier"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Alismatales", "family": "Araceae", "genus": "Philodendron", "species": "P. erubescens"},
        "specialInfo": "Features beautiful reddish stems and deep green leaves."
    },
    'Monstera adansonii(broken heart plant)': {
        "scientificName": "Monstera adansonii",
        "benefits": ["Reduces stress", "Improves mood"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Alismatales", "family": "Araceae", "genus": "Monstera", "species": "M. adansonii"},
        "specialInfo": "The holes in its leaves evolved to withstand heavy winds in tropical rainforests."
    },
    'Yucca plant (Yucca filamentosa:)': {
        "scientificName": "Yucca filamentosa",
        "benefits": ["Used to make soap from roots", "Anti-inflammatory"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Asparagales", "family": "Asparagaceae", "genus": "Yucca", "species": "Y. filamentosa"},
        "specialInfo": "Exclusively pollinated by the yucca moth in a mutually beneficial relationship."
    },
    'Araucaria Juss(monkey-puzzle tree )': {
        "scientificName": "Araucaria araucana",
        "benefits": ["Seeds are edible and highly nutritious"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Pinopsida", "order": "Pinales", "family": "Araucariaceae", "genus": "Araucaria", "species": "A. araucana"},
        "specialInfo": "Considered a living fossil, existing since the age of dinosaurs."
    },
    'Melia azedarach(Chinaberry tree)': {
        "scientificName": "Melia azedarach",
        "benefits": ["Insecticidal properties"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Sapindales", "family": "Meliaceae", "genus": "Melia", "species": "M. azedarach"},
        "specialInfo": "The seeds are commonly used to make rosary beads."
    },
    'Pencil cactus(Euphorbia tirucalli)': {
        "scientificName": "Euphorbia tirucalli",
        "benefits": ["Historically used as a source of rubber"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malpighiales", "family": "Euphorbiaceae", "genus": "Euphorbia", "species": "E. tirucalli"},
        "specialInfo": "Not a true cactus. Its milky latex is highly irritating to the skin and eyes."
    },
    'Oleander(nerium)': {
        "scientificName": "Nerium oleander",
        "benefits": ["Used carefully in heart medications"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Gentianales", "family": "Apocynaceae", "genus": "Nerium", "species": "N. oleander"},
        "specialInfo": "One of the most toxic commonly grown garden plants in the world."
    },
    'Moringa tree(Moringa oleifera)': {
        "scientificName": "Moringa oleifera",
        "benefits": ["Highly nutritious", "Used for water purification"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Brassicales", "family": "Moringaceae", "genus": "Moringa", "species": "M. oleifera"},
        "specialInfo": "Often called the 'Miracle Tree' due to its incredible nutritional profile."
    },
    'brazilwood\n(Caesalpinia brasiliensis )': {
        "scientificName": "Paubrasilia echinata",
        "benefits": ["Source of valuable red dye"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Paubrasilia", "species": "P. echinata"},
        "specialInfo": "The country of Brazil was actually named after this tree, not the other way around!"
    },
    'Pongam tree(Millettia pinnata)': {
        "scientificName": "Millettia pinnata",
        "benefits": ["Oil used for skin diseases", "Biodiesel source"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Millettia", "species": "M. pinnata"},
        "specialInfo": "Highly tolerant to salinity and can grow with its roots in salt water."
    },
    'Yellow catalpa ( Catalpa ovata.)': {
        "scientificName": "Catalpa ovata",
        "benefits": ["Timber used in cabinetry"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Lamiales", "family": "Bignoniaceae", "genus": "Catalpa", "species": "C. ovata"},
        "specialInfo": "Features beautiful orchid-like flowers and long seed pods."
    },
    "Bird's Nest Anthurium (Anthurium hookeri)": {
        "scientificName": "Anthurium hookeri",
        "benefits": ["Air filtration"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Alismatales", "family": "Araceae", "genus": "Anthurium", "species": "A. hookeri"},
        "specialInfo": "Grows as an epiphyte in the wild, catching falling debris in its 'nest' of leaves."
    },
    'Henna tree (Lawsonia inermis)': {
        "scientificName": "Lawsonia inermis",
        "benefits": ["Natural dye", "Cooling properties for skin"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Lythraceae", "genus": "Lawsonia", "species": "L. inermis"},
        "specialInfo": "Has been used since antiquity to dye skin, hair, and fingernails."
    },
    'Camphor tree (Cinnamomum camphora)': {
        "scientificName": "Cinnamomum camphora",
        "benefits": ["Used to extract camphor oil", "Decongestant"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Laurales", "family": "Lauraceae", "genus": "Cinnamomum", "species": "C. camphora"},
        "specialInfo": "Crushing the leaves releases a strong scent of Vicks VapoRub."
    },
    'Ti plant (Cordyline fruticosa)': {
        "scientificName": "Cordyline fruticosa",
        "benefits": ["Air purification"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Asparagales", "family": "Asparagaceae", "genus": "Cordyline", "species": "C. fruticosa"},
        "specialInfo": "Considered sacred in Hawaii and planted to ward off evil spirits."
    },
    'Indian Almond tree (Terminalia catappa)': {
        "scientificName": "Terminalia catappa",
        "benefits": ["Leaves used in aquariums to treat fish"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Combretaceae", "genus": "Terminalia", "species": "T. catappa"},
        "specialInfo": "Leaves turn vibrant red before falling, unusual for a tropical tree."
    },
    'Japanese Blueberry Tree (Elaeocarpus decipiens)': {
        "scientificName": "Elaeocarpus decipiens",
        "benefits": ["Ornamental shade"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Oxalidales", "family": "Elaeocarpaceae", "genus": "Elaeocarpus", "species": "E. decipiens"},
        "specialInfo": "Constantly drops a few brilliant red leaves year-round for a striking contrast."
    },
    'Weeping bottle brush  (Callistemon viminalis)': {
        "scientificName": "Callistemon viminalis",
        "benefits": ["Attracts pollinators"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Myrtaceae", "genus": "Callistemon", "species": "C. viminalis"},
        "specialInfo": "The spectacular red flowers look exactly like brushes used to clean bottles."
    },
    'False ashoka tree (Polyalthia longifolia)': {
        "scientificName": "Polyalthia longifolia",
        "benefits": ["Acoustic barrier against noise pollution"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Magnoliales", "family": "Annonaceae", "genus": "Polyalthia", "species": "P. longifolia"},
        "specialInfo": "Often planted in straight rows to form a tall, slender green wall."
    },
    'Indian tree of heaven (Ailanthus excelsa)': {
        "scientificName": "Ailanthus excelsa",
        "benefits": ["Bark used for fevers", "Soil erosion control"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Sapindales", "family": "Simaroubaceae", "genus": "Ailanthus", "species": "A. excelsa"},
        "specialInfo": "Grows incredibly fast, even in poor soil conditions."
    },
    'Silver carpet (Ophiopogon japonicus)': {
        "scientificName": "Ophiopogon japonicus",
        "benefits": ["Excellent ground cover", "Tolerates deep shade"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Liliopsida", "order": "Asparagales", "family": "Asparagaceae", "genus": "Ophiopogon", "species": "O. japonicus"},
        "specialInfo": "Known as Mondo Grass, though it is not a grass at all but closely related to lilies."
    },
    'Mulberry tree (Morus alba)': {
        "scientificName": "Morus alba",
        "benefits": ["Leaves lower blood sugar", "Nutritious berries"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Rosales", "family": "Moraceae", "genus": "Morus", "species": "M. alba"},
        "specialInfo": "The leaves are the exclusive food source for silkworms."
    },
    'Southern magnolia (Magnolia grandiflora)': {
        "scientificName": "Magnolia grandiflora",
        "benefits": ["Bark extracts used in cosmetics"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Magnoliales", "family": "Magnoliaceae", "genus": "Magnolia", "species": "M. grandiflora"},
        "specialInfo": "Evolved before bees appeared; the flowers are adapted for pollination by beetles."
    },
    'Agathi (Sesbania grandiflora)': {
        "scientificName": "Sesbania grandiflora",
        "benefits": ["Leaves and flowers are edible and rich in nutrients"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Sesbania", "species": "S. grandiflora"},
        "specialInfo": "Also known as the hummingbird tree due to the shape of its flowers."
    },
    'Yellow champa (Magnolia champaca)': {
        "scientificName": "Magnolia champaca",
        "benefits": ["Used in perfumes", "Headache relief"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Magnoliales", "family": "Magnoliaceae", "genus": "Magnolia", "species": "M. champaca"},
        "specialInfo": "The primary floral scent used in 'Joy', once the world's most expensive perfume."
    },
    'Honey locust (Gleditsia triacanthos)': {
        "scientificName": "Gleditsia triacanthos",
        "benefits": ["Seed pods are edible for wildlife"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Gleditsia", "species": "G. triacanthos"},
        "specialInfo": "Trunks of wild specimens are covered in massive, multi-branched thorns to deter extinct megafauna."
    },
    'Indian almond tree (Terminalia catappa)': {
        "scientificName": "Terminalia catappa",
        "benefits": ["Leaves condition water for aquarium fish"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Myrtales", "family": "Combretaceae", "genus": "Terminalia", "species": "T. catappa"},
        "specialInfo": "Produces an edible nut that tastes surprisingly like an almond."
    },
    'Cezera tree (Casuarina equisetifolia)': {
        "scientificName": "Casuarina equisetifolia",
        "benefits": ["Windbreak", "Nitrogen fixation"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fagales", "family": "Casuarinaceae", "genus": "Casuarina", "species": "C. equisetifolia"},
        "specialInfo": "Its needle-like 'leaves' are actually photosynthetic branchlets; the true leaves are tiny scales."
    },
    'Papaya (Carica papaya)': {
        "scientificName": "Carica papaya",
        "benefits": ["Aids digestion (papain)", "Rich in Vitamin C"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Brassicales", "family": "Caricaceae", "genus": "Carica", "species": "C. papaya"},
        "specialInfo": "Often called a tree, but it has a hollow, non-woody trunk resembling a giant herb."
    },
    'Baobab (Adansonia digitata)': {
        "scientificName": "Adansonia digitata",
        "benefits": ["Fruit is a superfood rich in Vitamin C"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Malvales", "family": "Malvaceae", "genus": "Adansonia", "species": "A. digitata"},
        "specialInfo": "Known as the 'Tree of Life', it can store thousands of liters of water in its massive trunk."
    },
    'Manila tamarind (Pithecellobium dulce)': {
        "scientificName": "Pithecellobium dulce",
        "benefits": ["Bark used for treating dysentery"],
        "taxonomy": {"kingdom": "Plantae", "phylum": "Tracheophyta", "class": "Magnoliopsida", "order": "Fabales", "family": "Fabaceae", "genus": "Pithecellobium", "species": "P. dulce"},
        "specialInfo": "The edible seed pods are twisted and sweet, resembling a thick spiral."
    }
}

file_path = r'c:\Users\mohit\RVCE\4th sem\Tree-Count\taxonomy_db.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We will inject the keys right before `}\n\n# Add fallback logic function`
search_target = "}\n\n# Add fallback logic function"

if search_target in content:
    lines_to_inject = []
    for key, val in NEW_ENTRIES.items():
        lines_to_inject.append(f"    {repr(key)}: {json.dumps(val, indent=4).replace('    ', '        ')},")
    
    injected_str = "\n".join(lines_to_inject) + "\n" + search_target
    content = content.replace(search_target, injected_str)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Injection successful.")
else:
    print("Could not find the target string!")
