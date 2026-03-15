# Data 15 tempat di Barcelona
barcelona_locations = {
    "barcelona": {
        "name": "Barcelona - La Ciudad Condal",
        "category": "city",
        "description": "Ibu kota Catalunya, Spanyol. Kota mediterania dengan arsitektur ikonik Gaudí, klub sepakbola terkenal (FC Barcelona), dan budaya Catalan yang kaya.",
        "neighbors": ["sagrada_familia", "park_guell", "camp_nou", "barceloneta"],
        
        # 15 Variabel Data Barcelona
        "area": "101.9 km²",
        "population": "1.62 juta jiwa (2024)",
        "nicknames": "Ciudad Condal, Barcelona la Rosa de Foc",
        "industries": "Pariwisata, Teknologi, Manufaktur, Fashion",
        "landmarks": "Sagrada Familia, Park Güell, Camp Nou, La Rambla, Gothic Quarter",
        "climate": "Mediterranean, suhu rata-rata 18°C, musim panas hangat, musim dingin ringan",
        "timezone": "Central European Time (CET/UTC+1), Summer (CEST/UTC+2)",
        "universities": "Universitat de Barcelona, Universitat Autònoma de Barcelona, Pompeu Fabra",
        "coordinates": "41.3851° N, 2.1734° E",
        "founded": "Abad ke-1 SM (sebagai koloni Romawi 'Barcino')",
        "famous_people": "Antoni Gaudí, Pablo Picasso (tinggal di sini), Joan Miró, Pep Guardiola",
        "sports": "FC Barcelona, RCD Espanyol, Circuit de Barcelona-Catalunya (F1)",
        "food": "Paella, Tapas, Crema Catalana, Jamón, Cava",
        "transportation": "Metro Barcelona, Rodalies, Trambaix, Aeroport del Prat (BCN)",
        "festivals": "La Mercè, Sant Jordi, Primavera Sound, Sonar Festival"
    },
    
    "sagrada_familia": {
        "name": "Sagrada Família",
        "category": "landmark",
        "description": "Karya megah Antoni Gaudí, basilika yang masih dalam pembangunan sejak 1882. Selesai diprediksi tahun 2026.",
        "neighbors": ["barcelona", "gaudi"],
        "architect": "Antoni Gaudí",
        "style": "Modernisme Catalan",
        "year_started": "1882"
    },
    
    "park_guell": {
        "name": "Park Güell",
        "category": "park",
        "description": "Taman publik dengan mosaik warna-warni karya Gaudí. Awalnya proyek perumahan mewah yang gagal.",
        "neighbors": ["barcelona", "gaudi"],
        "architect": "Antoni Gaudí",
        "year_built": "1914",
        "unesco": "1984"
    },
    
    "camp_nou": {
        "name": "Camp Nou",
        "category": "stadium",
        "description": "Stadion terbesar di Eropa dengan kapasitas 99.354 penonton. Markas FC Barcelona.",
        "neighbors": ["barcelona", "fc_barcelona"],
        "capacity": "99,354",
        "opened": "1957",
        "home_team": "FC Barcelona"
    },
    
    "fc_barcelona": {
        "name": "FC Barcelona",
        "category": "sports_club",
        "description": "Klub sepakbola legendaris dengan moto 'Més que un club'. Bermarkas di Camp Nou.",
        "neighbors": ["camp_nou", "barcelona"],
        "founded": "1899",
        "trophies": "27 La Liga, 31 Copa del Rey, 5 UCL",
        "stadium": "Camp Nou"
    },
    
    "barceloneta": {
        "name": "La Barceloneta",
        "category": "beach",
        "description": "Kawasan pantai populer dengan restoran seafood dan kehidupan malam.",
        "neighbors": ["barcelona", "port_olimpic"],
        "beach_length": "1.1 km",
        "activities": "Berenang, Voli pantai, Restaurant seafood"
    },
    
    "gothic_quarter": {
        "name": "Gothic Quarter (Barri Gòtic)",
        "category": "district",
        "description": "Kawasan kota tua dengan bangunan abad pertengahan, katedral, dan jalan-jalan sempit.",
        "neighbors": ["barcelona", "la_rambla"],
        "landmarks": ["Barcelona Cathedral", "Plaça del Rei", "Roman ruins"]
    },
    
    "la_rambla": {
        "name": "La Rambla",
        "category": "street",
        "description": "Jalan ikonik sepanjang 1.2 km dari Plaça Catalunya ke pelabuhan. Penuh pedagang kaki lima, kafe, dan seniman jalanan.",
        "neighbors": ["barcelona", "gothic_quarter", "barceloneta"],
        "length": "1.2 km",
        "market": "La Boqueria"
    },
    
    "montjuic": {
        "name": "Montjuïc",
        "category": "hill",
        "description": "Bukit dengan pemandangan kota, kastil, dan venue Olimpiade 1992.",
        "neighbors": ["barcelona", "placa_espanya"],
        "attractions": ["Castell de Montjuïc", "MNAC", "Magic Fountain"]
    },
    
    "gaudi": {
        "name": "Antoni Gaudí",
        "category": "person",
        "description": "Arsitek jenius Catalan, pelopor gerakan Modernisme. Karyanya di Barcelona jadi Warisan Dunia UNESCO.",
        "neighbors": ["sagrada_familia", "park_guell", "barcelona"],
        "born": "1852",
        "died": "1926",
        "masterpieces": ["Sagrada Família", "Casa Batlló", "Casa Milà", "Park Güell"]
    },
    
    "casa_batllo": {
        "name": "Casa Batlló",
        "category": "building",
        "description": "Karya Gaudí dengan fasad penuh warna dan bentuk organik. Dijuluki 'House of Bones'.",
        "neighbors": ["barcelona", "gaudi"],
        "architect": "Antoni Gaudí",
        "year": "1904-1906",
        "style": "Modernisme"
    },
    
    "casa_mila": {
        "name": "Casa Milà (La Pedrera)",
        "category": "building",
        "description": "Gedung apartemen karya Gaudí dengan atap yang dihiasi patung-patung aneh.",
        "neighbors": ["barcelona", "gaudi"],
        "architect": "Antoni Gaudí",
        "year": "1906-1912",
        "style": "Modernisme"
    },
    
    "mnac": {
        "name": "Museu Nacional d'Art de Catalunya",
        "category": "museum",
        "description": "Museum seni terbesar di Catalunya, bertempat di istana megah di Montjuïc.",
        "neighbors": ["montjuic", "barcelona"],
        "collection": "Seni Romawi, Gotik, Renaissance, Modern",
        "building": "Palau Nacional"
    },
    
    "port_olimpic": {
        "name": "Port Olímpic",
        "category": "harbor",
        "description": "Kawasan pelabuhan yang dibangun untuk Olimpiade 1992. Sekarang pusat restoran dan klub malam.",
        "neighbors": ["barceloneta", "barcelona"],
        "built": "1992",
        "marina_capacity": "740 slips"
    },
    
    "tibidabo": {
        "name": "Tibidabo",
        "category": "mountain",
        "description": "Gunung tertinggi di pegunungan Collserola dengan gereja dan taman hiburan vintage.",
        "neighbors": ["barcelona"],
        "height": "512 m",
        "attractions": ["Temple Expiatori del Sagrat Cor", "Parc d'Atraccions"]
    }
}

def get_all_locations():
    return barcelona_locations

def get_location(location_id):
    return barcelona_locations.get(location_id)

def search_by_keyword(keyword):
    keyword = keyword.lower().strip()
    results = []
    
    for loc_id, location in barcelona_locations.items():
        if keyword in location['name'].lower():
            results.append(loc_id)
            continue
        if keyword in location['category'].lower():
            results.append(loc_id)
            continue
        if keyword in location['description'].lower():
            results.append(loc_id)
            continue

        for key, value in location.items():
            if key in ['name', 'category', 'description', 'neighbors']:
                continue
            if isinstance(value, str) and keyword in value.lower():
                results.append(loc_id)
                break
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, str) and keyword in item.lower():
                        results.append(loc_id)
                        break
                if loc_id in results:
                    break

    return list(dict.fromkeys(results))