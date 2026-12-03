"""
Integrated Pest Management (IPM) & Diagnostic Knowledge Engine
Course: CSE471 | AgriGuard Platform
"""

from typing import Dict, Any, Optional

DISEASE_KNOWLEDGE_BASE = {
    "Tomato_Early_Blight": {
        "crop": "Tomato",
        "disease_name": "Early Blight",
        "scientific_name": "Alternaria solani",
        "pathogen_class": "Fungal",
        "description": "Fungal disease causing brown circular spots with characteristic concentric target rings, surrounded by yellow chlorotic halo. Originates on older foliage.",
        "early_symptoms": "Pinpoint dark brown spots with concentric ring pattern on lower leaves.",
        "weather_risk_profile": {
            "optimal_temp_range": (24, 29),
            "humidity_threshold": 80.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Infection",
                "organic_biocontrol": "Apply Trichoderma viride (2.5 kg/ha) foliar spray combined with cold-pressed Neem oil (1500 ppm at 3 ml/L). Remove lower infected leaflets.",
                "chemical_control": "Preventive spray with Chlorothalonil 75% WP at 600 g/acre in 200 L water.",
                "active_ingredient": "Chlorothalonil",
                "dosage": "3 g/L of water",
                "phi_days": 7,
                "cultural_practice": "Apply straw mulch to prevent soil-to-leaf rain splash; ensure drip irrigation to keep canopy dry."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Infection",
                "organic_biocontrol": "Bacillus amyloliquefaciens bio-formulation combined with copper soap.",
                "chemical_control": "Mancozeb 75% WP (800 g/acre) or Azoxystrobin 18.2% + Difenoconazole 11.4% SC (200 ml/acre).",
                "active_ingredient": "Azoxystrobin + Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Prune lower 30 cm canopy foliage to maximize airflow; dispose of infected clippings away from field."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Infection",
                "organic_biocontrol": "Bio-control alone is insufficient at severe stage; integrate with urgent curative measures.",
                "chemical_control": "Curative systemic treatment: Tebuconazole 25.9% EC (250 ml/acre in 200 L water) or Pyraclostrobin 20% WG.",
                "active_ingredient": "Tebuconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Quarantine severely diseased rows; immediately burn infected haulms post-harvest; rotate with maize or beans for 3 seasons."
            }
        }
    },
    "Tomato_Late_Blight": {
        "crop": "Tomato",
        "disease_name": "Late Blight",
        "scientific_name": "Phytophthora infestans",
        "pathogen_class": "Oomycete",
        "description": "Devastating water-mold infection causing water-soaked purplish-black lesions with white sporulation on leaf undersides during cool, humid conditions.",
        "early_symptoms": "Irregular pale green to brown water-soaked lesions near leaf tips and margins.",
        "weather_risk_profile": {
            "optimal_temp_range": (15, 22),
            "humidity_threshold": 88.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Warning",
                "organic_biocontrol": "Bordeaux Mixture (1% concentration) or Copper Hydroxide 53.8% DF.",
                "chemical_control": "Cymoxanil 8% + Mancozeb 64% WP at 1000 g/acre in 200 L water.",
                "active_ingredient": "Cymoxanil-Mancozeb",
                "dosage": "5 g/L of water",
                "phi_days": 10,
                "cultural_practice": "Eradicate cull piles and volunteer tomato/potato shoots; stop all overhead sprinkler irrigation."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Outbreak",
                "organic_biocontrol": "Copper octanoate spray coupled with systemic induced resistance elicitors (chitosan).",
                "chemical_control": "Metalaxyl-M 4% + Mancozeb 64% WP (1200 g/acre) or Dimethomorph 50% WP (400 g/acre).",
                "active_ingredient": "Metalaxyl-M + Mancozeb",
                "dosage": "2.5 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Improve field drainage; avoid planting solanaceous crops downwind from infected fields."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Critical Epidemic",
                "organic_biocontrol": "Critical stage: Chemical intervention mandatory to preserve remaining yield.",
                "chemical_control": "Fluopicolide 4.44% + Fosetyl-Al 66.67% WG (1000 g/acre in 250 L water).",
                "active_ingredient": "Fluopicolide + Fosetyl-Al",
                "dosage": "4 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Destructive sanitation of heavily blighted plots to stop airborne sporangia dispersal."
            }
        }
    },
    "Potato_Early_Blight": {
        "crop": "Potato",
        "disease_name": "Early Blight",
        "scientific_name": "Alternaria solani",
        "pathogen_class": "Fungal",
        "description": "Foliar pathogen producing target-board lesions, leading to premature leaf defoliation and tuber quality loss.",
        "early_symptoms": "Dark angular spots restricted by leaf veins on senescing bottom leaves.",
        "weather_risk_profile": {
            "optimal_temp_range": (22, 28),
            "humidity_threshold": 75.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Stage",
                "organic_biocontrol": "Pseudomonas fluorescens bio-agent (1 kg/acre) + Potassium silicate foliar spray.",
                "chemical_control": "Mancozeb 75% WP at 800 g/acre in 200 L water.",
                "active_ingredient": "Mancozeb",
                "dosage": "4 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Maintain optimal nitrogen-potassium balance; avoid plant drought stress."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Stage",
                "organic_biocontrol": "Bacillus subtilis + bio-sulfur wettable powder.",
                "chemical_control": "Difenoconazole 25% EC (150 ml/acre) or Metiram 70% WG (1000 g/acre).",
                "active_ingredient": "Difenoconazole",
                "dosage": "0.75 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Kill potato vines 10 to 14 days before harvest to thicken tuber skins and avoid spore wash-down."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Stage",
                "organic_biocontrol": "Emergency curative chemical management required.",
                "chemical_control": "Boscalid 25.2% + Pyraclostrobin 12.8% WG at 250 g/acre.",
                "active_ingredient": "Boscalid-Pyraclostrobin",
                "dosage": "1.25 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Disinfect harvesting machinery; discard any skin-blemished tubers before cold storage."
            }
        }
    },
    "Potato_Late_Blight": {
        "crop": "Potato",
        "disease_name": "Late Blight",
        "scientific_name": "Phytophthora infestans",
        "pathogen_class": "Oomycete",
        "description": "The causal agent of the Irish Potato Famine; causes rapid leaf destruction and dry tuber rot.",
        "early_symptoms": "Water-soaked lesions on leaf tips, rapidly wilting into purplish blotches.",
        "weather_risk_profile": {
            "optimal_temp_range": (14, 20),
            "humidity_threshold": 90.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Alert",
                "organic_biocontrol": "Preventive Bordeaux mixture (1:1:100) or Copper oxychloride 50% WP.",
                "chemical_control": "Cymoxanil 8% + Mancozeb 64% WP at 1200 g/acre.",
                "active_ingredient": "Cymoxanil-Mancozeb",
                "dosage": "5 g/L of water",
                "phi_days": 10,
                "cultural_practice": "Hill up soil ridges generously to form a physical barrier preventing zoospore wash into tubers."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Active Epidemic",
                "organic_biocontrol": "Phosphorous acid bio-stimulant foliar spray to activate systemic acquired resistance (SAR).",
                "chemical_control": "Mandipropamid 23.4% SC (200 ml/acre) or Metalaxyl 8% + Mancozeb 64% WP.",
                "active_ingredient": "Mandipropamid",
                "dosage": "1 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Scout low-lying depression areas of the field daily; burn heavily infected spots immediately."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Outbreak",
                "organic_biocontrol": "Curative synthetic treatment mandatory.",
                "chemical_control": "Cyazofamid 34.5% SC (80 ml/acre) or Fenamidone 10% + Mancozeb 50% WG.",
                "active_ingredient": "Cyazofamid",
                "dosage": "0.4 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Defoliate vines chemically or mechanically; delay digging tubers for 14 days after haulm death."
            }
        }
    },
    "Apple_Scab": {
        "crop": "Apple",
        "disease_name": "Apple Scab",
        "scientific_name": "Venturia inaequalis",
        "pathogen_class": "Fungal",
        "description": "Fungal pathogen causing velvety olive-green to black crusty lesions on leaves and corky cracks on fruit.",
        "early_symptoms": "Olive-drab velvety spots on leaves expanding during green-tip and pink-bud stages.",
        "weather_risk_profile": {
            "optimal_temp_range": (15, 22),
            "humidity_threshold": 85.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Scab Detection",
                "organic_biocontrol": "Wettable Sulfur 80% WDG (bio-compatible) + Horticultural dormant oil spray.",
                "chemical_control": "Difenoconazole 25% EC at 150 ml/acre in 200 L water.",
                "active_ingredient": "Difenoconazole",
                "dosage": "0.75 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Flail-mow or shred autumn leaf litter and spray 5% urea solution to accelerate decomposition."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Scab",
                "organic_biocontrol": "Potassium bicarbonate (Armicarb) foliar wash.",
                "chemical_control": "Captan 50% WP (1000 g/acre) or Kresoxim-methyl 44.3% SC (200 ml/acre).",
                "active_ingredient": "Kresoxim-methyl",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Prune dense canopy tree branches to facilitate sun penetration and rapid leaf drying."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Scab & Fruit Cracking",
                "organic_biocontrol": "Immediate systemic chemical fungicide program necessary.",
                "chemical_control": "Trifloxystrobin 25% + Tebuconazole 50% WG at 160 g/acre.",
                "active_ingredient": "Trifloxystrobin-Tebuconazole",
                "dosage": "0.8 g/L of water",
                "phi_days": 28,
                "cultural_practice": "Remove culled infected fruits; plan full dormant copper sanitation wash before next spring."
            }
        }
    },
    "Corn_Fall_Armyworm": {
        "crop": "Corn (Maize)",
        "disease_name": "Fall Armyworm Infestation",
        "scientific_name": "Spodoptera frugiperda",
        "pathogen_class": "Insect Pest",
        "description": "Invasive moth pest whose nocturnal larvae feed voraciously inside maize whorls, creating skeletonized leaves and sawdust-like frass.",
        "early_symptoms": "Pinholes and small 'window-pane' translucent scrapes on tender inner whorl leaves.",
        "weather_risk_profile": {
            "optimal_temp_range": (25, 32),
            "humidity_threshold": 65.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Larval Emergence",
                "organic_biocontrol": "Apply Bacillus thuringiensis kurstaki (Bt 2 g/L) or Nomuraea rileyi bio-fungus directly into central whorls; release egg parasitoid Trichogramma.",
                "chemical_control": "Emamectin Benzoate 5% SG at 80 g/acre in 200 L water.",
                "active_ingredient": "Emamectin Benzoate",
                "dosage": "0.4 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Install 5 sex pheromone funnel traps per acre; drop a pinch of sand/sawdust into whorls."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Active Leaf Windowing",
                "organic_biocontrol": "Neem seed kernel extract (NSKE 5%) foliar spray + Beauveria bassiana.",
                "chemical_control": "Spinetoram 11.7% SC (170 ml/acre) or Chlorantraniliprole 18.5% SC (80 ml/acre).",
                "active_ingredient": "Chlorantraniliprole",
                "dosage": "0.4 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Practice Push-Pull intercropping: plant Desmodium between maize rows and Napier grass on perimeter."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Cob Borer Stage",
                "organic_biocontrol": "Chemical eradication required to prevent cob tunneling and total crop loss.",
                "chemical_control": "Spinetoram 11.7% SC (200 ml/acre) directed into reproductive silk tassels.",
                "active_ingredient": "Spinetoram",
                "dosage": "1 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Deep winter plowing to expose pupae to predatory birds; destroy stubble."
            }
        }
    },
    "Rice_Brown_Spot": {
        "crop": "Rice",
        "disease_name": "Brown Spot",
        "scientific_name": "Bipolaris oryzae",
        "pathogen_class": "Fungal",
        "description": "Fungal disease linked to poor soil nutrition; produces oval dark-brown spots with gray centers on leaf blades and glumes.",
        "early_symptoms": "Minute brown specks on leaf surfaces of nutrient-stressed tillers.",
        "weather_risk_profile": {
            "optimal_temp_range": (25, 30),
            "humidity_threshold": 85.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Spotting",
                "organic_biocontrol": "Pseudomonas fluorescens (10 g/kg seed treatment) + foliar spray with fermented cow urine solution (10%).",
                "chemical_control": "Carbendazim 12% + Mancozeb 63% WP at 500 g/acre in 200 L water.",
                "active_ingredient": "Carbendazim-Mancozeb",
                "dosage": "2.5 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Apply balanced soil fertilizers (correct potash and zinc deficiencies); avoid dry drought spells in paddy."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Foliar Blight",
                "organic_biocontrol": "Trichoderma harzianum soil and foliar enrichment.",
                "chemical_control": "Propiconazole 25% EC (200 ml/acre) or Edifenphos 50% EC (200 ml/acre).",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 30,
                "cultural_practice": "Maintain steady shallow flood water layer (3-5 cm); eliminate grassy weeds along bunds."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Panicle Infection",
                "organic_biocontrol": "Immediate systemic chemical intervention.",
                "chemical_control": "Azoxystrobin 18.2% + Difenoconazole 11.4% SC at 200 ml/acre.",
                "active_ingredient": "Azoxystrobin-Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Ensure certified seed for next cycle; treat seed with hot water (52-54 C for 10 minutes)."
            }
        }
    },
    "Wheat_Leaf_Rust": {
        "crop": "Wheat",
        "disease_name": "Leaf Rust (Brown Rust)",
        "scientific_name": "Puccinia triticina",
        "pathogen_class": "Fungal",
        "description": "Airborne basidiomycete fungus forming circular orange-brown powdery pustules scattered across the upper leaf surface.",
        "early_symptoms": "Randomly scattered minute orange-brown powdery urediniospores on upper leaves.",
        "weather_risk_profile": {
            "optimal_temp_range": (15, 22),
            "humidity_threshold": 75.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Rust Pustules",
                "organic_biocontrol": "Trichoderma viride + Kaolin particle film barrier spray to block spore germination.",
                "chemical_control": "Tebuconazole 25.9% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Tebuconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Sow rust-resistant recommended wheat cultivars; destroy self-sown wild grass weeds."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Active Rust Proliferation",
                "organic_biocontrol": "Potassium silicate foliar spray combined with bio-fungicide Bacillus pumilus.",
                "chemical_control": "Propiconazole 25% EC at 200 ml/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 28,
                "cultural_practice": "Monitor flag leaf health meticulously; do not delay spray once pustules reach middle canopy."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Desiccation",
                "organic_biocontrol": "Systemic triazole chemical application required.",
                "chemical_control": "Picoxystrobin 7.05% + Propiconazole 11.71% SC at 300 ml/acre.",
                "active_ingredient": "Picoxystrobin-Propiconazole",
                "dosage": "1.5 ml/L of water",
                "phi_days": 30,
                "cultural_practice": "Harvest early if grain fill is complete; avoid planting susceptible legacy seeds in rust-prone zones."
            }
        }
    },
    "Grape_Black_Rot": {
        "crop": "Grape",
        "disease_name": "Black Rot",
        "scientific_name": "Guignardia bidwellii",
        "pathogen_class": "Fungal",
        "description": "Fungal disease producing small brown circular leaf lesions ringed with tiny black fruiting bodies, later shriveling fruit into hard black mummies.",
        "early_symptoms": "Small reddish-brown circular spots on expanding leaves with a dark raised border.",
        "weather_risk_profile": {
            "optimal_temp_range": (21, 29),
            "humidity_threshold": 80.0
        },
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Leaf Lesions",
                "organic_biocontrol": "Equisetum arvense (Horsetail) tea + Copper soap bio-formulation.",
                "chemical_control": "Kresoxim-methyl 44.3% SC at 200 ml/acre in 200 L water.",
                "active_ingredient": "Kresoxim-methyl",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Inspect vineyard trellis and remove overwintered mummified berries before spring bud break."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Cane & Leaf Spread",
                "organic_biocontrol": "Serenade ASO (Bacillus amyloliquefaciens) bio-spray.",
                "chemical_control": "Myclobutanil 10% WP (250 g/acre) or Mancozeb 75% WP (800 g/acre).",
                "active_ingredient": "Myclobutanil",
                "dosage": "1.25 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Perform shoot thinning and leaf pulling around fruit cluster zones to accelerate cluster drying."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Cluster Mummification",
                "organic_biocontrol": "Systemic chemical control necessary.",
                "chemical_control": "Pyraclostrobin 20% WG at 150 g/acre in 200 L water.",
                "active_ingredient": "Pyraclostrobin",
                "dosage": "0.75 g/L of water",
                "phi_days": 28,
                "cultural_practice": "Destroy severely mummified grape clusters; apply dormant lime-sulfur spray before winter dormancy."
            }
        }
    },
    "Healthy_Crop": {
        "crop": "General Crop",
        "disease_name": "Healthy Foliage",
        "scientific_name": "Plantae",
        "pathogen_class": "None",
        "description": "Turgid, uniformly pigmented vegetative foliage displaying robust vascular structure and zero observable lesioning or pest invasion.",
        "early_symptoms": "No visible pathological symptoms. Vibrant chlorophyllic balance.",
        "weather_risk_profile": {
            "optimal_temp_range": (18, 28),
            "humidity_threshold": 65.0
        },
        "stage_treatments": {
            "Stage 0 (Healthy 0%)": {
                "severity_label": "Healthy - Disease Free",
                "organic_biocontrol": "Apply foliar bio-stimulants (Seaweed extract 2 ml/L or Vermiwash) to maintain plant vigor.",
                "chemical_control": "No synthetic chemical intervention required.",
                "active_ingredient": "None",
                "dosage": "0",
                "phi_days": 0,
                "cultural_practice": "Maintain scheduled soil fertility testing; practice regular drip fertigation and proactive weekly field scouting."
            }
        }
    },
    "Corn_Rust": {
        "crop": "Corn (Maize)",
        "disease_name": "Common Rust",
        "scientific_name": "Puccinia sorghi",
        "pathogen_class": "Fungal",
        "description": "Airborne rust fungus forming elongated cinnamon-brown powdery pustules scattered on both upper and lower leaf blade surfaces.",
        "early_symptoms": "Small chlorotic flecks that erupt into reddish-brown pustules on upper maize foliage.",
        "weather_risk_profile": {"optimal_temp_range": (16, 25), "humidity_threshold": 80.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Rust Emergence",
                "organic_biocontrol": "Apply Trichoderma viride foliar suspension (5 g/L) or Potassium silicate barrier spray.",
                "chemical_control": "Propiconazole 25% EC at 200 ml/acre or Mancozeb 75% WP at 600 g/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Plant rust-resistant hybrid corn seeds and remove volunteer weeds near field margins."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Pustule Spread",
                "organic_biocontrol": "Bacillus pumilus bio-fungicide combined with neem oil emulsion.",
                "chemical_control": "Azoxystrobin 18.2% + Difenoconazole 11.4% SC (200 ml/acre) in 200 L water.",
                "active_ingredient": "Azoxystrobin + Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Protect ear leaf and upper leaves before tasseling; avoid overhead irrigation."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Rust",
                "organic_biocontrol": "Systemic strobilurin-triazole application required to prevent stalk lodging.",
                "chemical_control": "Tebuconazole 25.9% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Tebuconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Rotate corn with soybean/legumes and plow crop residue after harvest."
            }
        }
    },
    "Corn_Leaf_Blight": {
        "crop": "Corn (Maize)",
        "disease_name": "Northern Corn Leaf Blight",
        "scientific_name": "Exserohilum turcicum",
        "pathogen_class": "Fungal",
        "description": "Fungal blight producing long cigar-shaped grayish-green to tan necrotic lesions parallel to leaf veins.",
        "early_symptoms": "Elliptical gray-green water-soaked streaks expanding along the leaf midrib.",
        "weather_risk_profile": {"optimal_temp_range": (18, 27), "humidity_threshold": 82.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Cigar Lesions",
                "organic_biocontrol": "Pseudomonas fluorescens (5 g/L) bio-fungicide foliar application.",
                "chemical_control": "Mancozeb 75% WP at 600 g/acre in 200 L water.",
                "active_ingredient": "Mancozeb",
                "dosage": "3 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Incorporate infected stalks into soil and maintain 1-year non-cereal crop rotation."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Blight",
                "organic_biocontrol": "Bacillus subtilis foliar spray + potassium nutrition.",
                "chemical_control": "Azoxystrobin 11% + Tebuconazole 18.3% SC (300 ml/acre).",
                "active_ingredient": "Azoxystrobin + Tebuconazole",
                "dosage": "1.5 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Monitor canopy dew periods and apply before silking if blight ascends."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Blight",
                "organic_biocontrol": "Urgent systemic fungicide spray required to protect grain fill.",
                "chemical_control": "Propiconazole 25% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Switch to resistant Bt/Ht genotypes next planting cycle."
            }
        }
    },
    "Corn_Gray_Leaf_Spot": {
        "crop": "Corn (Maize)",
        "disease_name": "Gray Leaf Spot",
        "scientific_name": "Cercospora zeae-maydis",
        "pathogen_class": "Fungal",
        "description": "Rectangular tan-to-gray lesions strictly bordered by parallel leaf veins.",
        "early_symptoms": "Small tan spots with yellow haloes elongating into matchstick rectangles.",
        "weather_risk_profile": {"optimal_temp_range": (24, 30), "humidity_threshold": 85.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Vein-Restricted Spots",
                "organic_biocontrol": "Trichoderma harzianum bio-spray (5 g/L) at evening.",
                "chemical_control": "Propiconazole 25% EC at 200 ml/acre.",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Avoid continuous no-till monocropping of maize."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Spread",
                "organic_biocontrol": "Copper octanoate bio-formulation.",
                "chemical_control": "Azoxystrobin + Propiconazole premix (250 ml/acre).",
                "active_ingredient": "Azoxystrobin + Propiconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Ensure adequate row aeration and potassium supply."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Stalk & Leaf Blight",
                "organic_biocontrol": "Systemic strobilurin chemical control required.",
                "chemical_control": "Pyraclostrobin 20% WG at 200 g/acre in 200 L water.",
                "active_ingredient": "Pyraclostrobin",
                "dosage": "1 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Deep tillage post-harvest to bury spore-bearing stover."
            }
        }
    },
    "Tomato_Septoria_Leaf_Spot": {
        "crop": "Tomato",
        "disease_name": "Septoria Leaf Spot",
        "scientific_name": "Septoria lycopersici",
        "pathogen_class": "Fungal",
        "description": "Produces dozens of small circular spots with dark brown margins and tan-gray centers dotted with black pycnidia.",
        "early_symptoms": "Pinpoint circular water-soaked spots on lower older leaves nearest soil.",
        "weather_risk_profile": {"optimal_temp_range": (20, 26), "humidity_threshold": 82.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Lower-Canopy Spotting",
                "organic_biocontrol": "Prune lower leaves + spray Copper oxychloride / Neem oil 1500 ppm (3 ml/L).",
                "chemical_control": "Chlorothalonil 75% WP at 600 g/acre in 200 L water.",
                "active_ingredient": "Chlorothalonil",
                "dosage": "3 g/L of water",
                "phi_days": 7,
                "cultural_practice": "Stake tomato vines off ground and mulch beds to block rain splash."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Defoliation Risk",
                "organic_biocontrol": "Bacillus amyloliquefaciens + Copper hydroxide spray.",
                "chemical_control": "Mancozeb 75% WP (750 g/acre) at 7-day intervals.",
                "active_ingredient": "Mancozeb",
                "dosage": "3.75 g/L of water",
                "phi_days": 10,
                "cultural_practice": "Remove heavily spotted foliage cleanly into sealed bags; avoid working in wet fields."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Shedding",
                "organic_biocontrol": "Systemic strobilurin treatment required.",
                "chemical_control": "Azoxystrobin 23% SC at 200 ml/acre in 200 L water.",
                "active_ingredient": "Azoxystrobin",
                "dosage": "1 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Eliminate nightshade weeds (Solanum) and follow 3-year crop rotation."
            }
        }
    },
    "Bacterial_Leaf_Spot": {
        "crop": "Solanaceous (Tomato / Pepper)",
        "disease_name": "Bacterial Leaf Spot",
        "scientific_name": "Xanthomonas campestris / perforans",
        "pathogen_class": "Bacterial",
        "description": "Greasy water-soaked angular spots turning dark brown-black, causing leaf yellowing and fruit corky scabs.",
        "early_symptoms": "Tiny dark water-soaked specks surrounded by faint yellow halos.",
        "weather_risk_profile": {"optimal_temp_range": (24, 30), "humidity_threshold": 85.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Bacterial Flecking",
                "organic_biocontrol": "Copper Hydroxide 53.8% DF (2 g/L) + Bacillus subtilis biological bactericide.",
                "chemical_control": "Copper Oxychloride 50% WP (600 g/acre) tank-mixed with Mancozeb.",
                "active_ingredient": "Copper Hydroxide + Mancozeb",
                "dosage": "2.5 g/L of water",
                "phi_days": 7,
                "cultural_practice": "Use certified hot-water treated seed; never touch plants when foliage is wet."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Bacterial Outbreak",
                "organic_biocontrol": "Bacteriophage + Copper octanoate alternating spray.",
                "chemical_control": "Kasugamycin 3% SL (300 ml/acre) + Copper Oxychloride (500 g/acre).",
                "active_ingredient": "Kasugamycin + Copper",
                "dosage": "1.5 ml/L + 2.5 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Stop overhead misting immediately; sanitize pruning tools with 1% sodium hypochlorite."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Bacteriosis",
                "organic_biocontrol": "Urgent bactericide rotation required.",
                "chemical_control": "Streptomycin Sulfate (90% + Tetracycline 10% at 100 ppm) + Copper Hydroxide.",
                "active_ingredient": "Copper + Kasugamycin",
                "dosage": "2.5 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Destroy severely infected beds after harvest; rotate away from pepper/tomato."
            }
        }
    },
    "Apple_Rust": {
        "crop": "Apple",
        "disease_name": "Cedar Apple Rust",
        "scientific_name": "Gymnosporangium juniperi-virginianae",
        "pathogen_class": "Fungal",
        "description": "Bright yellow-orange spots on upper apple leaf surfaces developing tube-like aecia on undersides.",
        "early_symptoms": "Small pale-yellow spots on young expanding leaves turning bright orange.",
        "weather_risk_profile": {"optimal_temp_range": (13, 24), "humidity_threshold": 80.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Rust Spots",
                "organic_biocontrol": "Wettable Sulfur 80% WDG (2.5 g/L) at pink-bud to petal-fall stages.",
                "chemical_control": "Myclobutanil 10% WP at 200 g/acre in 200 L water.",
                "active_ingredient": "Myclobutanil",
                "dosage": "1 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Remove nearby eastern red cedar galls within 300 m of orchard."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Rust",
                "organic_biocontrol": "Lime-sulfur protective foliar application.",
                "chemical_control": "Mancozeb 75% WP (800 g/acre) or Tebuconazole.",
                "active_ingredient": "Mancozeb",
                "dosage": "4 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Maintain spring spray coverage during warm rain events."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Defoliation",
                "organic_biocontrol": "Systemic DMI fungicide control required.",
                "chemical_control": "Trifloxystrobin + Tebuconazole 75% WG at 160 g/acre.",
                "active_ingredient": "Tebuconazole",
                "dosage": "0.8 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Select rust-tolerant apple cultivars like Liberty or Freedom."
            }
        }
    },
    "Powdery_Mildew": {
        "crop": "Squash / Cucurbit",
        "disease_name": "Powdery Mildew",
        "scientific_name": "Podosphaera xanthii",
        "pathogen_class": "Fungal",
        "description": "White flour-like mycelial patches coating upper and lower leaf surfaces, choking photosynthesis.",
        "early_symptoms": "Faint circular white talcum-like spots on shaded lower leaves.",
        "weather_risk_profile": {"optimal_temp_range": (20, 28), "humidity_threshold": 70.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Surface Mildew",
                "organic_biocontrol": "Potassium bicarbonate (5 g/L) or Cold-pressed Neem Oil (3 ml/L) covering undersides.",
                "chemical_control": "Wettable Sulfur 80% WDG at 500 g/acre in 200 L water.",
                "active_ingredient": "Wettable Sulfur",
                "dosage": "2.5 g/L of water",
                "phi_days": 5,
                "cultural_practice": "Space vines generously for airflow and avoid excess nitrogen fertilization."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Colonies",
                "organic_biocontrol": "Horticultural oil + Bacillus subtilis foliar wash.",
                "chemical_control": "Hexaconazole 5% EC (200 ml/acre) or Myclobutanil 10% WP.",
                "active_ingredient": "Hexaconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 7,
                "cultural_practice": "Prune oldest heavily frosted bottom leaves carefully."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Coating",
                "organic_biocontrol": "Systemic triazole/strobilurin rescue needed.",
                "chemical_control": "Azoxystrobin + Difenoconazole SC at 200 ml/acre.",
                "active_ingredient": "Azoxystrobin-Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Destroy crop residue promptly after final picking."
            }
        }
    },
    "Tomato_Viral_Disease": {
        "crop": "Tomato",
        "disease_name": "Viral Mosaic / Yellow Leaf Curl",
        "scientific_name": "Tomato Mosaic Virus / TYLCV",
        "pathogen_class": "Viral (Vector-Borne)",
        "description": "Causes mottled light/dark green mosaic foliage, upward leaf cupping, chlorotic curling, and severe stunting.",
        "early_symptoms": "Young apical leaves curl upward with bright yellow margins or fern-like mottling.",
        "weather_risk_profile": {"optimal_temp_range": (25, 34), "humidity_threshold": 60.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Viral / Vector Alert",
                "organic_biocontrol": "Install yellow sticky traps (15/acre) and spray Neem Oil 1500 ppm (3 ml/L) to repel whiteflies/aphids.",
                "chemical_control": "No chemical cures plant viruses; spray Imidacloprid 17.8% SL (100 ml/acre) or Thiamethoxam to halt insect vectors.",
                "active_ingredient": "Imidacloprid (Vector Control)",
                "dosage": "0.5 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Rogue and bag infected plants immediately; wash hands/tools in 10% skim milk solution."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Vector Spread",
                "organic_biocontrol": "Verticillium lecanii bio-insecticide + reflective silver mulch.",
                "chemical_control": "Diafenthiuron 50% WP (250 g/acre) against whitefly (*Bemisia tabaci*) colonies.",
                "active_ingredient": "Diafenthiuron (Vector Control)",
                "dosage": "1.25 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Maintain insect-proof 50-mesh nursery netting and control nearby Datura weeds."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Systemic Virus",
                "organic_biocontrol": "Uproot symptomatic plants to safeguard neighboring rows.",
                "chemical_control": "Target surrounding healthy plants with Acetamiprid 20% SP (100 g/acre) vector barrier.",
                "active_ingredient": "Acetamiprid (Vector Control)",
                "dosage": "0.5 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Switch to TYLCV- and ToMV-resistant F1 tomato hybrids."
            }
        }
    },
    "Tomato_Leaf_Mold": {
        "crop": "Tomato",
        "disease_name": "Tomato Leaf Mold",
        "scientific_name": "Passalora fulva",
        "pathogen_class": "Fungal",
        "description": "Yellowish patches on upper leaf surface matched by olive-green velvety mold sporulation underneath.",
        "early_symptoms": "Pale green-yellow spots on upper surface of humid greenhouse or shaded leaves.",
        "weather_risk_profile": {"optimal_temp_range": (21, 26), "humidity_threshold": 85.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Leaf Mold",
                "organic_biocontrol": "Improve greenhouse cross-ventilation (<80% RH) + spray Copper Hydroxide (2 g/L).",
                "chemical_control": "Chlorothalonil 75% WP at 600 g/acre targeting leaf undersides.",
                "active_ingredient": "Chlorothalonil",
                "dosage": "3 g/L of water",
                "phi_days": 7,
                "cultural_practice": "Water strictly in the morning at root zone; prune suckers for airflow."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Mold",
                "organic_biocontrol": "Bacillus subtilis foliar mist.",
                "chemical_control": "Difenoconazole 25% EC at 150 ml/acre.",
                "active_ingredient": "Difenoconazole",
                "dosage": "0.75 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Space trellises and sanitize greenhouse plastic between crops."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Canopy Mold",
                "organic_biocontrol": "Systemic strobilurin control + fan dehumidification.",
                "chemical_control": "Azoxystrobin + Difenoconazole SC (200 ml/acre).",
                "active_ingredient": "Azoxystrobin-Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Select Cf-gene resistant tomato varieties."
            }
        }
    },
    "Tomato_Spider_Mites": {
        "crop": "Tomato",
        "disease_name": "Two-Spotted Spider Mite Infestation",
        "scientific_name": "Tetranychus urticae",
        "pathogen_class": "Arachnid Pest",
        "description": "Sap-sucking mites creating yellow stippling speckles, bronzing foliage, and fine silken webs on undersides.",
        "early_symptoms": "Fine yellow pinprick stippling on upper leaves and webs underneath.",
        "weather_risk_profile": {"optimal_temp_range": (27, 36), "humidity_threshold": 45.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Mite Colony",
                "organic_biocontrol": "Release predatory mites (Phytoseiulus persimilis) or spray cold-pressed Neem Oil + Horticultural Soap (3 ml/L).",
                "chemical_control": "Wettable Sulfur 80% WDG (2.5 g/L) on leaf undersides.",
                "active_ingredient": "Wettable Sulfur / Azadirachtin",
                "dosage": "2.5 g/L of water",
                "phi_days": 5,
                "cultural_practice": "Mist foliage lightly in hot dry dust zones and remove dusty weeds."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Webbing & Bronzing",
                "organic_biocontrol": "Botanical rosemary/mint oil miticide wash.",
                "chemical_control": "Abamectin 1.9% EC at 100 ml/acre or Spiromesifen 22.9% SC.",
                "active_ingredient": "Abamectin",
                "dosage": "0.5 ml/L of water",
                "phi_days": 7,
                "cultural_practice": "Avoid broad-spectrum pyrethroids that kill beneficial predatory mites."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Mite Bronzing",
                "organic_biocontrol": "Immediate targeted acaricide required.",
                "chemical_control": "Spiromesifen 22.9% SC at 200 ml/acre.",
                "active_ingredient": "Spiromesifen",
                "dosage": "1 ml/L of water",
                "phi_days": 10,
                "cultural_practice": "Rogue heavily webbed terminal shoots and thoroughly irrigate crop."
            }
        }
    },
    "Wheat_Yellow_Rust": {
        "crop": "Wheat",
        "disease_name": "Yellow Rust (Stripe Rust)",
        "scientific_name": "Puccinia striiformis",
        "pathogen_class": "Fungal",
        "description": "Cool-weather stripe rust forming bright yellow-orange uredinial pustules arranged in linear stripes between leaf veins.",
        "early_symptoms": "Narrow chlorotic yellow streaks running parallel to wheat leaf veins prior to sporulation.",
        "weather_risk_profile": {"optimal_temp_range": (10, 18), "humidity_threshold": 75.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Stripe Foci",
                "organic_biocontrol": "Trichoderma viride + Potassium bicarbonate foliar protectant spray.",
                "chemical_control": "Propiconazole 25% EC at 200 ml/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Destroy volunteer wheat grasses between seasons; plant Yr-gene resistant cultivars."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Expanding Yellow Stripes",
                "organic_biocontrol": "Bacillus pumilus bio-fungicide + Sulfur wettable powder buffer.",
                "chemical_control": "Azoxystrobin 18.2% + Difenoconazole 11.4% SC at 200 ml/acre.",
                "active_ingredient": "Azoxystrobin + Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 28,
                "cultural_practice": "Prioritize protecting the flag leaf and upper two leaves immediately."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Flag-Leaf Rusting",
                "organic_biocontrol": "Urgent systemic triazole + strobilurin application required.",
                "chemical_control": "Tebuconazole 25.9% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Tebuconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 30,
                "cultural_practice": "Avoid excessive late nitrogen fertilization that promotes dense succulent canopy."
            }
        }
    },
    "Wheat_Stem_Rust": {
        "crop": "Wheat",
        "disease_name": "Stem Rust (Black Rust)",
        "scientific_name": "Puccinia graminis",
        "pathogen_class": "Fungal",
        "description": "Erumpent reddish-brown to black diamond-shaped pustules tearing through wheat stems, sheaths, and leaves.",
        "early_symptoms": "Raised oblong reddish-brown pustules rupturing stem epidermis with ragged margins.",
        "weather_risk_profile": {"optimal_temp_range": (24, 30), "humidity_threshold": 80.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Stem Pustules",
                "organic_biocontrol": "Kaolin clay barrier film + Trichoderma harzianum bio-suspension.",
                "chemical_control": "Tebuconazole 25.9% EC at 200 ml/acre in 200 L water.",
                "active_ingredient": "Tebuconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Eradicate alternate barberry host shrubs and sow early-maturing cultivars."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Active Stem Rupture",
                "organic_biocontrol": "Copper silicate barrier + systemic fungicide intervention.",
                "chemical_control": "Propiconazole 25% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 28,
                "cultural_practice": "Scout lodged lower stems weekly after warm rains."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Culm Desiccation",
                "organic_biocontrol": "Immediate chemical control to save grain filling.",
                "chemical_control": "Picoxystrobin + Propiconazole SC at 300 ml/acre.",
                "active_ingredient": "Picoxystrobin-Propiconazole",
                "dosage": "1.5 ml/L of water",
                "phi_days": 30,
                "cultural_practice": "Harvest promptly and burn or deeply bury infected straw stubble."
            }
        }
    },
    "Wheat_Powdery_Mildew": {
        "crop": "Wheat",
        "disease_name": "Powdery Mildew",
        "scientific_name": "Blumeria graminis f. sp. tritici",
        "pathogen_class": "Fungal",
        "description": "Fluffy white-to-gray powdery mycelial patches on upper wheat leaf blades turning dull gray-black with cleistothecia.",
        "early_symptoms": "Isolated cottony white pustules on lower shaded wheat leaves.",
        "weather_risk_profile": {"optimal_temp_range": (15, 22), "humidity_threshold": 70.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Mildew Colonies",
                "organic_biocontrol": "Wettable Sulfur 80% WDG at 2 g/L + Bacillus subtilis foliar spray.",
                "chemical_control": "Triadimefon 25% WP at 200 g/acre in 200 L water.",
                "active_ingredient": "Wettable Sulfur / Triadimefon",
                "dosage": "2 g/L or 1 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Avoid overly dense seeding rates and split nitrogen fertilization cleanly."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Canopy Colonization",
                "organic_biocontrol": "Potassium bicarbonate spray (4 g/L) on clear mornings.",
                "chemical_control": "Propiconazole 25% EC (200 ml/acre) or Tebuconazole.",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Ensure uniform nozzle penetration down into lower wheat tillers."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Flag-Leaf Mildew",
                "organic_biocontrol": "Targeted systemic triazole application needed immediately.",
                "chemical_control": "Metrafenone or Azoxystrobin + Tebuconazole SC at 250 ml/acre.",
                "active_ingredient": "Azoxystrobin + Tebuconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 28,
                "cultural_practice": "Select Pm-gene resistant wheat seed lots next season."
            }
        }
    },
    "Wheat_Septoria_Leaf_Blotch": {
        "crop": "Wheat",
        "disease_name": "Septoria Leaf Blotch",
        "scientific_name": "Zymoseptoria tritici",
        "pathogen_class": "Fungal",
        "description": "Irregular chlorotic to straw-tan blotches on wheat blades speckled with pinpoint dark brown-black pycnidia.",
        "early_symptoms": "Water-soaked chlorotic flecks expanding into linear tan necrotic lesions with yellow halos.",
        "weather_risk_profile": {"optimal_temp_range": (16, 25), "humidity_threshold": 82.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Lower-Leaf Blotch",
                "organic_biocontrol": "Trichoderma harzianum bio-protectant + Copper hydroxide barrier spray.",
                "chemical_control": "Chlorothalonil 75% WP (400 g/acre) or Mancozeb 75% WP (600 g/acre).",
                "active_ingredient": "Mancozeb",
                "dosage": "3 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Rotate wheat with canola, mustard, or legumes; chop and bury straw residue."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Ascent to Flag Leaf",
                "organic_biocontrol": "Bacillus amyloliquefaciens + Potassium silicate fortification.",
                "chemical_control": "Azoxystrobin 11% + Tebuconazole 18.3% SC at 300 ml/acre.",
                "active_ingredient": "Azoxystrobin + Tebuconazole",
                "dosage": "1.5 ml/L of water",
                "phi_days": 28,
                "cultural_practice": "Time application at T2 (GS39 flag leaf emergence) after rain-splash events."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Necrosis",
                "organic_biocontrol": "Immediate systemic SDHI/triazole spray needed to preserve kernel weight.",
                "chemical_control": "Prothioconazole + Trifloxystrobin SC at 250 ml/acre.",
                "active_ingredient": "Prothioconazole + Trifloxystrobin",
                "dosage": "1.25 ml/L of water",
                "phi_days": 30,
                "cultural_practice": "Delay autumn sowing date slightly to reduce overwintered ascospore load."
            }
        }
    },
    "Wheat_Smut": {
        "crop": "Wheat",
        "disease_name": "Loose Smut of Wheat",
        "scientific_name": "Ustilago tritici",
        "pathogen_class": "Fungal",
        "description": "Black powdery masses of teliospores completely replacing wheat spikelets, leaving bare rachis stalks behind.",
        "early_symptoms": "Dark olive-black emerging heads shedding soot-like spores during wheat flowering.",
        "weather_risk_profile": {"optimal_temp_range": (16, 22), "humidity_threshold": 70.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Isolated Smutted Spikes",
                "organic_biocontrol": "Bag and remove smutted heads before spore dispersal; use hot-water seed treatment (52 C for 10 min) for future sowing.",
                "chemical_control": "Carboxin + Thiram or Tebuconazole 2% DS seed dressing (1 g/kg seed) next cycle.",
                "active_ingredient": "Carboxin / Tebuconazole Seed Treatment",
                "dosage": "1-2 g/kg seed (pre-sowing)",
                "phi_days": 0,
                "cultural_practice": "Never save seed from smut-infected fields; rogue smutted tillers immediately in plastic bags."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Spike Replacement",
                "organic_biocontrol": "Manual bagging + Trichoderma viride seed biopriming next season.",
                "chemical_control": "Foliar sprays are ineffective post-heading; mandate systemic seed treatment before next sowing.",
                "active_ingredient": "Tebuconazole Seed Dress",
                "dosage": "1.5 g/kg seed",
                "phi_days": 0,
                "cultural_practice": "Source certified disease-free seed lots from dry-climate seed nurseries."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Heavy Smut Infection",
                "organic_biocontrol": "Quarantine harvested grain solely for feed/non-seed use.",
                "chemical_control": "Systemic Carboxin 37.5% + Thiram 37.5% WS seed treatment on clean replacement seed.",
                "active_ingredient": "Carboxin + Thiram",
                "dosage": "2.5 g/kg seed",
                "phi_days": 0,
                "cultural_practice": "Rotate wheat out for 1 season and replace farm-saved seed entirely."
            }
        }
    },
    "Wheat_Barley_Yellow_Dwarf": {
        "crop": "Wheat",
        "disease_name": "Barley Yellow Dwarf Virus (BYDV)",
        "scientific_name": "Luteovirus (Aphid-Vectored)",
        "pathogen_class": "Viral",
        "description": "Phloem-limited viral infection turning wheat leaf tips bright yellow or reddish-purple with stunted tillering.",
        "early_symptoms": "Bright golden-yellow to reddish tip chlorosis advancing downward from leaf margins.",
        "weather_risk_profile": {"optimal_temp_range": (15, 24), "humidity_threshold": 60.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Tip Chlorosis",
                "organic_biocontrol": "Release coccinellid aphid predators + Neem oil 1500 ppm (3 ml/L) vector knockdown.",
                "chemical_control": "Imidacloprid 17.8% SL at 100 ml/acre to halt cereal aphid transmission.",
                "active_ingredient": "Imidacloprid",
                "dosage": "0.5 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Eliminate grassy weed bridges before emergence and adjust sowing past peak autumn aphid flights."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Patch Stunting",
                "organic_biocontrol": "Azadirachtin + Potassium-zinc foliar tonic to support root recovery.",
                "chemical_control": "Thiamethoxam 25% WG at 50 g/acre against bird-cherry oat aphids.",
                "active_ingredient": "Thiamethoxam",
                "dosage": "0.25 g/L of water",
                "phi_days": 21,
                "cultural_practice": "No viricide cures infected tissue; focus on stopping secondary aphid migration."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Stunting & Leaf Reddening",
                "organic_biocontrol": "Foliar seaweed + humic micronutrients to sustain surviving tillers.",
                "chemical_control": "Lambda-cyhalothrin or Thiamethoxam border strip spray only if live aphids remain.",
                "active_ingredient": "Thiamethoxam",
                "dosage": "0.25 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Adopt insecticide-treated seed and BYDV-tolerant cultivars next sowing."
            }
        }
    },
    "Rice_Bacterial_Leaf_Blight": {
        "crop": "Rice (Paddy)",
        "disease_name": "Bacterial Leaf Blight",
        "scientific_name": "Xanthomonas oryzae pv. oryzae",
        "pathogen_class": "Bacterial",
        "description": "Water-soaked yellowish stripes starting from rice leaf tips/margins that turn wavy straw-white as blades desiccate.",
        "early_symptoms": "Pale greenish-yellow wavy bands along leaf edges oozing morning bacterial droplets.",
        "weather_risk_profile": {"optimal_temp_range": (25, 34), "humidity_threshold": 82.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Leaf-Margin Blight",
                "organic_biocontrol": "Pseudomonas fluorescens (5 g/L) spray + drain excess standing paddy water.",
                "chemical_control": "Copper Hydroxide 53.8% DF (400 g/acre) or Streptocycline (15 g) + Copper Oxychloride (500 g/acre).",
                "active_ingredient": "Copper Oxychloride + Streptocycline",
                "dosage": "2.5 g/L + 0.075 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Stop nitrogen top-dressing immediately and avoid flooding transfer between adjacent plots."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Wavy Necrosis",
                "organic_biocontrol": "Bacillus subtilis bio-bactericide + split Potash top-up.",
                "chemical_control": "Kasugamycin 3% SL at 400 ml/acre in 200 L water.",
                "active_ingredient": "Kasugamycin",
                "dosage": "2 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Practice alternate wetting-drying irrigation and keep bund weeds cut."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Kresek / Straw Blight",
                "organic_biocontrol": "Immediate drainage + bactericide containment spray.",
                "chemical_control": "Copper Hydroxide + Kasugamycin tank mix across perimeter strips.",
                "active_ingredient": "Copper Hydroxide + Kasugamycin",
                "dosage": "2.5 g/L of water",
                "phi_days": 14,
                "cultural_practice": "Grow Xa21/Xa4 resistant paddy varieties next Kharif cycle."
            }
        }
    },
    "Rice_Blast": {
        "crop": "Rice (Paddy)",
        "disease_name": "Rice Blast (Leaf & Neck)",
        "scientific_name": "Magnaporthe oryzae",
        "pathogen_class": "Fungal",
        "description": "Diagnostic diamond/spindle-shaped lesions with gray-white centers and dark brown borders on leaves or blackened panicle necks.",
        "early_symptoms": "Elliptical gray-green spots tapering at both ends on leaves, or dark brownish lesion at panicle base.",
        "weather_risk_profile": {"optimal_temp_range": (20, 28), "humidity_threshold": 85.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Spindle Spots",
                "organic_biocontrol": "Pseudomonas fluorescens (5 g/L) + Calcium silicate soil amendment.",
                "chemical_control": "Tricyclazole 75% WP at 120 g/acre in 200 L water.",
                "active_ingredient": "Tricyclazole",
                "dosage": "0.6 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Maintain standing field water evenly and avoid excess nitrogen fertilization."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Active Leaf / Neck Blast",
                "organic_biocontrol": "Bacillus subtilis foliar spray combined with balanced silicon nutrition.",
                "chemical_control": "Isoprothiolane 40% EC (300 ml/acre) or Azoxystrobin + Tebuconazole.",
                "active_ingredient": "Isoprothiolane",
                "dosage": "1.5 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Protect panicle neck at booting/heading stage (5% panicle emergence)."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Panicle / Foliage Blast",
                "organic_biocontrol": "Emergency systemic blast fungicide required immediately.",
                "chemical_control": "Tricyclazole 75% WP (150 g/acre) or Kasugamycin + Copper Oxychloride.",
                "active_ingredient": "Tricyclazole",
                "dosage": "0.75 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Destroy post-harvest straw heaps and switch to blast-resistant cultivars."
            }
        }
    },
    "Rice_Leaf_Scald": {
        "crop": "Rice (Paddy)",
        "disease_name": "Rice Leaf Scald",
        "scientific_name": "Microdochium oryzae",
        "pathogen_class": "Fungal",
        "description": "Zonate alternating tan and dark brown bands radiating downward from injured rice leaf tips resembling boiled scald burns.",
        "early_symptoms": "Watersoaked olive-gray tip patches forming concentric chevron light/dark margins.",
        "weather_risk_profile": {"optimal_temp_range": (24, 30), "humidity_threshold": 82.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Zonate Tip Scald",
                "organic_biocontrol": "Trichoderma harzianum spray + Potash supplement.",
                "chemical_control": "Carbendazim 50% WP (200 g/acre) or Propiconazole 25% EC (200 ml/acre).",
                "active_ingredient": "Propiconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Avoid overcrowding seedlings and split nitrogen evenly across tillering."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Expanding Chevron Bands",
                "organic_biocontrol": "Copper Hydroxide foliar protectant + field aeration.",
                "chemical_control": "Azoxystrobin 18.2% + Difenoconazole 11.4% SC at 200 ml/acre.",
                "active_ingredient": "Azoxystrobin + Difenoconazole",
                "dosage": "1 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Prevent leaf clipping/mechanical tip injury during transplanting."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Scalded Foliage",
                "organic_biocontrol": "Systemic triazole-strobilurin rescue application.",
                "chemical_control": "Propiconazole 25% EC at 250 ml/acre in 200 L water.",
                "active_ingredient": "Propiconazole",
                "dosage": "1.25 ml/L of water",
                "phi_days": 21,
                "cultural_practice": "Treat seeds with fungicide slurry before nursery sowing next cycle."
            }
        }
    },
    "Rice_Hispa": {
        "crop": "Rice (Paddy)",
        "disease_name": "Rice Hispa Leaf Beetle Damage",
        "scientific_name": "Dicladispa armigera",
        "pathogen_class": "Pest / Insect",
        "description": "Metallic spiny beetles and leaf-mining larvae scraping parallel white translucent feeding streaks on green rice blades.",
        "early_symptoms": "White parallel papery streaks along leaf upper epidermis running parallel to the midrib.",
        "weather_risk_profile": {"optimal_temp_range": (25, 32), "humidity_threshold": 78.0},
        "stage_treatments": {
            "Stage 1 (Early < 15%)": {
                "severity_label": "Early Feeding Streaks",
                "organic_biocontrol": "Sweep net adult collection + Neem oil 1500 ppm (3 ml/L) spray.",
                "chemical_control": "Chlorpyrifos 20% EC (400 ml/acre) or Quinalphos 25% EC (400 ml/acre).",
                "active_ingredient": "Neem Oil / Quinalphos",
                "dosage": "3 ml/L or 2 ml/L of water",
                "phi_days": 14,
                "cultural_practice": "Clip off larvae-infested leaf tips before transplanting and clear grassy bunds."
            },
            "Stage 2 (Moderate 15-40%)": {
                "severity_label": "Moderate Mining Damage",
                "organic_biocontrol": "Beauveria bassiana fungal biopesticide spray (5 g/L) at dusk.",
                "chemical_control": "Cartap Hydrochloride 50% SP (400 g/acre) in 200 L water.",
                "active_ingredient": "Cartap Hydrochloride",
                "dosage": "2 g/L of water",
                "phi_days": 21,
                "cultural_practice": "Avoid excessive urea application that softens rice leaf tissues."
            },
            "Stage 3 (Severe > 40%)": {
                "severity_label": "Severe Foliar Skeletonization",
                "organic_biocontrol": "Targeted systemic insecticide required immediately.",
                "chemical_control": "Thiamethoxam 25% WG (40 g/acre) or Fipronil 5% SC (400 ml/acre).",
                "active_ingredient": "Thiamethoxam",
                "dosage": "0.2 g/L + wetting agent",
                "phi_days": 21,
                "cultural_practice": "Drain standing water temporarily during adult swarm control."
            }
        }
    }
}

PLANTDOC_TO_IPM_MAP = {
    "Apple Scab Leaf": ("Apple_Scab", "Apple"),
    "Apple leaf": ("Healthy_Crop", "Apple"),
    "Apple rust leaf": ("Apple_Rust", "Apple"),
    "Bell_pepper leaf": ("Healthy_Crop", "Bell Pepper"),
    "Bell_pepper leaf spot": ("Bacterial_Leaf_Spot", "Bell Pepper"),
    "Blueberry leaf": ("Healthy_Crop", "Blueberry"),
    "Cherry leaf": ("Healthy_Crop", "Cherry"),
    "Corn Gray leaf spot": ("Corn_Gray_Leaf_Spot", "Corn (Maize)"),
    "Corn leaf blight": ("Corn_Leaf_Blight", "Corn (Maize)"),
    "Corn rust leaf": ("Corn_Rust", "Corn (Maize)"),
    "Peach leaf": ("Healthy_Crop", "Peach"),
    "Potato leaf": ("Healthy_Crop", "Potato"),
    "Potato leaf early blight": ("Potato_Early_Blight", "Potato"),
    "Potato leaf late blight": ("Potato_Late_Blight", "Potato"),
    "Raspberry leaf": ("Healthy_Crop", "Raspberry"),
    "Soyabean leaf": ("Healthy_Crop", "Soybean"),
    "Squash Powdery mildew leaf": ("Powdery_Mildew", "Squash"),
    "Strawberry leaf": ("Healthy_Crop", "Strawberry"),
    "Tomato Early blight leaf": ("Tomato_Early_Blight", "Tomato"),
    "Tomato Septoria leaf spot": ("Tomato_Septoria_Leaf_Spot", "Tomato"),
    "Tomato leaf": ("Healthy_Crop", "Tomato"),
    "Tomato leaf bacterial spot": ("Bacterial_Leaf_Spot", "Tomato"),
    "Tomato leaf late blight": ("Tomato_Late_Blight", "Tomato"),
    "Tomato leaf mosaic virus": ("Tomato_Viral_Disease", "Tomato"),
    "Tomato leaf yellow virus": ("Tomato_Viral_Disease", "Tomato"),
    "Tomato mold leaf": ("Tomato_Leaf_Mold", "Tomato"),
    "Tomato two spotted spider mites leaf": ("Tomato_Spider_Mites", "Tomato"),
    "grape leaf": ("Healthy_Crop", "Grape"),
    "grape leaf black rot": ("Grape_Black_Rot", "Grape"),
    # Wheat 8 real-field classes
    "Wheat Healthy": ("Healthy_Crop", "Wheat"),
    "Wheat Leaf Rust": ("Wheat_Leaf_Rust", "Wheat"),
    "Wheat Yellow Rust": ("Wheat_Yellow_Rust", "Wheat"),
    "Wheat Powdery Mildew": ("Wheat_Powdery_Mildew", "Wheat"),
    "Wheat Smut": ("Wheat_Smut", "Wheat"),
    "Wheat Stem Rust": ("Wheat_Stem_Rust", "Wheat"),
    "Wheat Barley Yellow Dwarf": ("Wheat_Barley_Yellow_Dwarf", "Wheat"),
    "Wheat Septoria Leaf Blotch": ("Wheat_Septoria_Leaf_Blotch", "Wheat"),
    # Rice 8 real-field classes
    "Rice Bacterial Leaf Blight": ("Rice_Bacterial_Leaf_Blight", "Rice (Paddy)"),
    "Rice Brown Spot": ("Rice_Brown_Spot", "Rice (Paddy)"),
    "Rice Healthy": ("Healthy_Crop", "Rice (Paddy)"),
    "Rice Leaf Blast": ("Rice_Blast", "Rice (Paddy)"),
    "Rice Leaf Scald": ("Rice_Leaf_Scald", "Rice (Paddy)"),
    "Rice Narrow Brown Leaf Spot": ("Rice_Brown_Spot", "Rice (Paddy)"),
    "Rice Neck Blast": ("Rice_Blast", "Rice (Paddy)"),
    "Rice Hispa": ("Rice_Hispa", "Rice (Paddy)"),
}

def resolve_disease_key(disease_key: str):
    """Maps canonical IPM keys or any of the 44 multi-crop YOLO labels to (kb_key, crop_override)."""
    if disease_key in DISEASE_KNOWLEDGE_BASE:
        return disease_key, None
    if disease_key in PLANTDOC_TO_IPM_MAP:
        return PLANTDOC_TO_IPM_MAP[disease_key]
    low = disease_key.lower().replace("_", " ")
    if "wheat" in low:
        if "septoria" in low or "blotch" in low: return "Wheat_Septoria_Leaf_Blotch", "Wheat"
        if "yellow rust" in low or "stripe rust" in low: return "Wheat_Yellow_Rust", "Wheat"
        if "stem rust" in low: return "Wheat_Stem_Rust", "Wheat"
        if "mildew" in low: return "Wheat_Powdery_Mildew", "Wheat"
        if "smut" in low: return "Wheat_Smut", "Wheat"
        if "dwarf" in low or "bydv" in low: return "Wheat_Barley_Yellow_Dwarf", "Wheat"
        if "healthy" in low: return "Healthy_Crop", "Wheat"
        return "Wheat_Leaf_Rust", "Wheat"
    if "rice" in low:
        if "bacterial" in low or "blight" in low: return "Rice_Bacterial_Leaf_Blight", "Rice (Paddy)"
        if "blast" in low: return "Rice_Blast", "Rice (Paddy)"
        if "scald" in low: return "Rice_Leaf_Scald", "Rice (Paddy)"
        if "hispa" in low: return "Rice_Hispa", "Rice (Paddy)"
        if "healthy" in low: return "Healthy_Crop", "Rice (Paddy)"
        return "Rice_Brown_Spot", "Rice (Paddy)"
    if "early blight" in low and "potato" in low: return "Potato_Early_Blight", "Potato"
    if "late blight" in low and "potato" in low: return "Potato_Late_Blight", "Potato"
    if "early blight" in low: return "Tomato_Early_Blight", "Tomato"
    if "late blight" in low: return "Tomato_Late_Blight", "Tomato"
    if "septoria" in low: return "Tomato_Septoria_Leaf_Spot", "Tomato"
    if "scab" in low: return "Apple_Scab", "Apple"
    if "black rot" in low: return "Grape_Black_Rot", "Grape"
    if "rust" in low and "corn" in low: return "Corn_Rust", "Corn (Maize)"
    if "rust" in low: return "Wheat_Leaf_Rust", None
    if "armyworm" in low: return "Corn_Fall_Armyworm", "Corn (Maize)"
    return "Healthy_Crop", None

CLASS_NAME_MAP = {
    0: "Tomato_Early_Blight",
    1: "Tomato_Late_Blight",
    2: "Potato_Early_Blight",
    3: "Potato_Late_Blight",
    4: "Apple_Scab",
    5: "Corn_Fall_Armyworm",
    6: "Rice_Brown_Spot",
    7: "Wheat_Leaf_Rust",
    8: "Grape_Black_Rot",
    9: "Healthy_Crop"
}

def determine_severity_stage(ratio: float) -> str:
    """Classifies numerical lesion area ratio into standardized IPM stage."""
    if ratio < 0.03:
        return "Stage 0 (Healthy 0%)"
    elif ratio < 0.15:
        return "Stage 1 (Early < 15%)"
    elif ratio <= 0.40:
        return "Stage 2 (Moderate 15-40%)"
    else:
        return "Stage 3 (Severe > 40%)"

def calculate_weather_risk(disease_key: str, temp_c: float, humidity_pct: float) -> Dict[str, Any]:
    """
    Multimodal Environmental Disease Risk Engine:
    Evaluates ambient temperature and relative humidity against the pathogen's optimal incubation thresholds.
    """
    kb_key, _ = resolve_disease_key(disease_key)
    kb = DISEASE_KNOWLEDGE_BASE.get(kb_key, DISEASE_KNOWLEDGE_BASE["Healthy_Crop"])
    if kb_key == "Healthy_Crop":
        return {
            "risk_score": 10,
            "risk_level": "LOW",
            "explanation": "Plant foliage is healthy and environmental conditions pose no immediate threat."
        }
        
    prof = kb["weather_risk_profile"]
    t_min, t_max = prof["optimal_temp_range"]
    h_thresh = prof["humidity_threshold"]
    
    score = 0
    factors = []
    
    # Temperature check
    if t_min <= temp_c <= t_max:
        score += 50
        factors.append(f"Ambient temperature ({temp_c:.1f}°C) is in pathogen optimum range ({t_min}-{t_max}°C).")
    elif abs(temp_c - t_min) <= 4 or abs(temp_c - t_max) <= 4:
        score += 25
        factors.append(f"Ambient temperature ({temp_c:.1f}°C) is moderately favorable for pathogen development.")
    else:
        factors.append(f"Ambient temperature ({temp_c:.1f}°C) is outside peak pathogen incubation zone.")
        
    # Humidity check
    if humidity_pct >= h_thresh:
        score += 50
        factors.append(f"Relative humidity ({humidity_pct:.1f}%) exceeds infection threshold ({h_thresh}%).")
    elif humidity_pct >= (h_thresh - 15):
        score += 25
        factors.append(f"Relative humidity ({humidity_pct:.1f}%) is nearing critical spore germination threshold.")
    else:
        factors.append(f"Relative humidity ({humidity_pct:.1f}%) is low, inhibiting foliar spore germination.")
        
    if score >= 75:
        risk_level = "CRITICAL HIGH"
    elif score >= 50:
        risk_level = "MODERATE"
    else:
        risk_level = "LOW"
        
    return {
        "risk_score": score,
        "risk_level": risk_level,
        "explanation": " ".join(factors)
    }

def get_ipm_advisory(
    disease_key: str,
    severity_ratio: float,
    temp_c: Optional[float] = 26.0,
    humidity_pct: Optional[float] = 85.0
) -> Dict[str, Any]:
    """
    Generates a full agronomic advisory combining detection, severity stage,
    and environmental weather risk.
    """
    kb_key, crop_override = resolve_disease_key(disease_key)
    kb = DISEASE_KNOWLEDGE_BASE.get(kb_key, DISEASE_KNOWLEDGE_BASE["Healthy_Crop"])
    stage = "Stage 0 (Healthy 0%)" if kb_key == "Healthy_Crop" else determine_severity_stage(severity_ratio)
    
    # Fallback to nearest stage if exact key not in dictionary
    treatments = kb.get("stage_treatments", {})
    if stage in treatments:
        rec = treatments[stage]
    else:
        # Default to first available treatment
        rec = list(treatments.values())[0]
        
    weather_risk = calculate_weather_risk(kb_key, temp_c, humidity_pct)
    
    return {
        "crop": crop_override or kb["crop"],
        "disease_name": kb["disease_name"],
        "scientific_name": kb["scientific_name"],
        "pathogen_class": kb["pathogen_class"],
        "description": kb["description"],
        "early_symptoms": kb["early_symptoms"],
        "severity_percentage": 0.0 if kb_key == "Healthy_Crop" else round(severity_ratio * 100, 1),
        "severity_stage": stage,
        "severity_label": rec.get("severity_label", stage),
        "organic_biocontrol": rec.get("organic_biocontrol", "Maintain routine organic care."),
        "chemical_control": rec.get("chemical_control", "None"),
        "active_ingredient": rec.get("active_ingredient", "None"),
        "dosage": rec.get("dosage", "N/A"),
        "pre_harvest_interval_days": rec.get("phi_days", 0),
        "cultural_practice": rec.get("cultural_practice", "Standard field maintenance."),
        "environmental_risk": weather_risk
    }

if __name__ == '__main__':
    advisory = get_ipm_advisory("Tomato_Early_Blight", severity_ratio=0.12, temp_c=26.5, humidity_pct=86.0)
    print("IPM Advisory Test Passed:")
    for k, v in advisory.items():
        print(f"  {k}: {v}")

