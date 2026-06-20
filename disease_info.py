"""
disease_info.py
===============
Disease information database for AgriGuard AI.

Contains a comprehensive Python dictionary (DISEASE_INFO) mapping every
class label to its medical/agronomical details.  Using a plain dict keeps
the data transparent and easy to explain in a college viva or project report.

Structure of each entry:
  description  – 2-3 sentence plain-English summary
  symptoms     – list of observable signs on leaves/plant
  causes       – primary pathogen or abiotic cause
  severity     – "Low" | "Medium" | "High"
  best_practices – only present for Healthy entries; farming tips

Author  : Saket Raj
Course  : B.Tech AIML
College : BMS College of Engineering
"""

DISEASE_INFO = {

    # ── APPLE ──────────────────────────────────────────────────────────────────
    "Apple - Apple Scab": {
        "description": (
            "Apple scab is one of the most common and damaging diseases of apple "
            "trees worldwide, caused by the fungus Venturia inaequalis. It spreads "
            "rapidly during cool, wet spring weather and can cause severe defoliation."
        ),
        "symptoms": [
            "Olive-green to brown velvety spots on leaf surfaces",
            "Leaves may curl, pucker, and drop prematurely",
            "Dark, scabby lesions on fruit skin",
            "Fruit may crack and become misshapen",
        ],
        "causes": "Fungus: Venturia inaequalis; thrives in humid, cool conditions (15–24 °C)",
        "severity": "High",
    },

    "Apple - Black Rot": {
        "description": (
            "Black rot is a destructive fungal disease caused by Botryosphaeria obtusa "
            "affecting apple trees. It can infect leaves, fruit, and bark, causing "
            "significant economic losses if left unmanaged."
        ),
        "symptoms": [
            "Circular 'frog-eye' leaf spots with purple margins and tan centres",
            "Mummified fruit that turns black and shrivels",
            "Reddish-brown cankers on twigs and branches",
            "Premature defoliation in severe infections",
        ],
        "causes": "Fungus: Botryosphaeria obtusa; enters through wounds and pruning cuts",
        "severity": "High",
    },

    "Apple - Cedar Apple Rust": {
        "description": (
            "Cedar apple rust is a fungal disease caused by Gymnosporangium juniperi-virginianae "
            "that requires two host plants (apple and cedar/juniper) to complete its life cycle. "
            "It causes bright orange spots on leaves that reduce photosynthesis."
        ),
        "symptoms": [
            "Bright orange-yellow spots on upper leaf surface in spring",
            "Tube-like structures (aecia) on the underside of leaves",
            "Premature leaf drop and weakened trees",
            "Reduced fruit yield in heavily infected trees",
        ],
        "causes": "Fungus: Gymnosporangium juniperi-virginianae; alternate host: Eastern red cedar",
        "severity": "Medium",
    },

    "Apple - Healthy": {
        "description": (
            "The apple plant shows no signs of disease or stress. Leaves are uniformly "
            "green, firm, and well-formed. The plant is in optimal health for continued "
            "growth and fruit production."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Prune trees annually to improve air circulation and light penetration",
            "Apply balanced NPK fertiliser in early spring",
            "Maintain soil pH between 6.0 and 7.0 for optimal nutrient uptake",
            "Conduct weekly scouting for early signs of pests or disease",
            "Mulch around the base to retain moisture and suppress weeds",
        ],
    },

    # ── BLUEBERRY ──────────────────────────────────────────────────────────────
    "Blueberry - Healthy": {
        "description": (
            "The blueberry plant is in excellent health with vibrant green foliage "
            "and no visible disease symptoms. Optimal soil acidity and moisture levels "
            "are supporting healthy growth."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Maintain soil pH between 4.5 and 5.5 (blueberries prefer acidic soil)",
            "Water consistently; avoid waterlogging",
            "Apply sulphur-based fertiliser to maintain acidity",
            "Net plants during fruiting season to prevent bird damage",
            "Prune old canes after harvest to encourage new growth",
        ],
    },

    # ── CHERRY ─────────────────────────────────────────────────────────────────
    "Cherry - Powdery Mildew": {
        "description": (
            "Cherry powdery mildew is caused by the fungus Podosphaera clandestina "
            "and is one of the most widespread cherry diseases. A white powdery coating "
            "covers leaves and shoots, reducing photosynthesis and fruit quality."
        ),
        "symptoms": [
            "White powdery coating on young leaves and shoots",
            "Leaves curl upward and may turn brown at the edges",
            "Stunted shoot growth in heavily infected trees",
            "Reduced fruit size and quality",
        ],
        "causes": "Fungus: Podosphaera clandestina; spreads through airborne spores in warm, dry conditions",
        "severity": "Medium",
    },

    "Cherry - Healthy": {
        "description": (
            "The cherry plant displays healthy, glossy green leaves with no signs "
            "of fungal, bacterial, or viral infection. The tree is producing normal "
            "vegetative growth consistent with good agricultural practices."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Apply dormant oil spray before bud break to control overwintering pests",
            "Thin fruit clusters to improve fruit size and reduce disease risk",
            "Avoid overhead irrigation to keep foliage dry",
            "Fertilise with a balanced formula after harvest",
            "Remove and destroy fallen leaves to reduce fungal spore carryover",
        ],
    },

    # ── CORN (MAIZE) ───────────────────────────────────────────────────────────
    "Corn - Cercospora Leaf Spot": {
        "description": (
            "Cercospora leaf spot (also called Grey Leaf Spot) is a fungal disease "
            "caused by Cercospora zeae-maydis. It is one of the most yield-limiting "
            "foliar diseases in maize, especially under warm and humid conditions."
        ),
        "symptoms": [
            "Rectangular tan-to-grey lesions with parallel sides, limited by leaf veins",
            "Lesions may coalesce causing large dead areas on leaves",
            "Premature drying and death of lower leaves first",
            "Severe infection can kill entire plant",
        ],
        "causes": "Fungus: Cercospora zeae-maydis; encouraged by warm (25–30 °C), humid weather",
        "severity": "High",
    },

    "Corn - Common Rust": {
        "description": (
            "Common rust of corn is caused by the fungus Puccinia sorghi and is "
            "widespread in maize-growing regions. It reduces yield by disrupting "
            "photosynthesis and increasing water loss through leaf lesions."
        ),
        "symptoms": [
            "Brick-red to brown oval pustules (uredia) on both leaf surfaces",
            "Pustules rupture to release reddish-brown powdery spores",
            "Yellowing of leaves around pustule clusters",
            "Severe infection causes leaves to dry out prematurely",
        ],
        "causes": "Fungus: Puccinia sorghi; spreads by airborne urediniospores",
        "severity": "Medium",
    },

    "Corn - Northern Leaf Blight": {
        "description": (
            "Northern Corn Leaf Blight (NCLB) is a significant foliar disease caused "
            "by the fungus Exserohilum turcicum. Long, cigar-shaped lesions on leaves "
            "can cause yield losses up to 50% in susceptible hybrids under favourable conditions."
        ),
        "symptoms": [
            "Long (2.5–15 cm) tan, cigar-shaped lesions with wavy grey-green borders",
            "Lesions start on lower leaves and progress upward",
            "Dark fungal sporulation visible on lesion surface",
            "Premature death of infected leaves",
        ],
        "causes": "Fungus: Exserohilum turcicum; thrives in cool, moist weather (18–27 °C)",
        "severity": "High",
    },

    "Corn - Healthy": {
        "description": (
            "The corn plant is in excellent condition with bright green, upright leaves "
            "and no signs of fungal or bacterial infection. Growth and development "
            "are progressing normally."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Rotate crops yearly to break disease and pest cycles",
            "Select rust- and blight-resistant hybrids",
            "Ensure proper spacing (60–75 cm between rows) for air circulation",
            "Apply balanced N-P-K fertiliser at sowing and top-dress with nitrogen at knee-high stage",
            "Monitor fields weekly for early signs of leaf diseases",
        ],
    },

    # ── GRAPE ──────────────────────────────────────────────────────────────────
    "Grape - Black Rot": {
        "description": (
            "Grape black rot is caused by the fungus Guignardia bidwellii and can "
            "destroy an entire crop if conditions are favourable. It infects all "
            "green parts of the vine, with fruit being most susceptible."
        ),
        "symptoms": [
            "Small, circular, reddish-brown spots on leaves with dark borders",
            "Black, shrivelled mummified berries (most distinctive symptom)",
            "Black pycnidia (fruiting bodies) visible in leaf lesion centres",
            "Brown lesions on stems and tendrils",
        ],
        "causes": "Fungus: Guignardia bidwellii; spreads during warm, wet periods",
        "severity": "High",
    },

    "Grape - Esca (Black Measles)": {
        "description": (
            "Esca is a complex grapevine trunk disease involving multiple fungal pathogens "
            "(Phaeomoniella chlamydospora, Phaeoacremonium spp.). It causes progressive wood "
            "decay and is one of the most economically damaging grapevine diseases globally."
        ),
        "symptoms": [
            "Tiger-stripe pattern: interveinal chlorosis and necrosis on leaves",
            "Dark spots on berries ('measles' appearance)",
            "Internal wood discolouration and rot when trunk is cross-sectioned",
            "Sudden vine collapse ('apoplexy') in severe cases",
        ],
        "causes": "Fungal complex: Phaeomoniella chlamydospora & Phaeoacremonium spp.; enters through pruning wounds",
        "severity": "High",
    },

    "Grape - Leaf Blight": {
        "description": (
            "Grape leaf blight (Isariopsis Leaf Spot) is caused by the fungus Pseudocercospora "
            "vitis. While less severe than black rot, repeated infections weaken vines "
            "and reduce fruit quality over successive seasons."
        ),
        "symptoms": [
            "Irregular dark-brown spots on upper leaf surface",
            "Greyish-white sporulation on the underside of leaves",
            "Premature defoliation in moderate to heavy infections",
            "Reduced berry sugar content and delayed ripening",
        ],
        "causes": "Fungus: Pseudocercospora vitis (formerly Isariopsis clavispora)",
        "severity": "Medium",
    },

    "Grape - Healthy": {
        "description": (
            "The grapevine shows healthy, deep-green foliage with no signs of fungal, "
            "bacterial, or viral disease. Leaf shape and colour are normal, and the "
            "vine is growing vigorously."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Prune vines in late winter to open the canopy and improve spray penetration",
            "Apply preventive copper or sulphur fungicide sprays before bloom",
            "Train vines on trellises to keep foliage off the ground",
            "Monitor soil moisture; avoid over-irrigation that promotes fungal growth",
            "Regularly remove and destroy mummified berries and infected wood",
        ],
    },

    # ── ORANGE ─────────────────────────────────────────────────────────────────
    "Orange - Huanglongbing (Citrus Greening)": {
        "description": (
            "Huanglongbing (HLB), also called Citrus Greening, is considered the most "
            "destructive citrus disease worldwide with no known cure. It is caused by "
            "the bacterium Candidatus Liberibacter asiaticus and transmitted by the "
            "Asian citrus psyllid insect."
        ),
        "symptoms": [
            "Asymmetric yellowing (blotchy mottle) of leaves",
            "Small, lopsided fruit that remains green at harvest",
            "Bitter, salty, or off-flavoured juice in infected fruit",
            "Dieback of branches and general tree decline",
        ],
        "causes": "Bacterium: Candidatus Liberibacter asiaticus; vector: Diaphorina citri (Asian citrus psyllid)",
        "severity": "High",
    },

    # ── PEACH ──────────────────────────────────────────────────────────────────
    "Peach - Bacterial Spot": {
        "description": (
            "Peach bacterial spot is caused by Xanthomonas arboricola pv. pruni and "
            "affects leaves, fruit, and twigs. It is one of the most common and damaging "
            "peach diseases in humid climates, causing significant marketable yield losses."
        ),
        "symptoms": [
            "Water-soaked spots on leaves that turn purple-brown with yellow halos",
            "Leaf tissue may fall out leaving a 'shothole' appearance",
            "Dark, sunken lesions on fruit surface",
            "Premature fruit drop and cracking",
        ],
        "causes": "Bacterium: Xanthomonas arboricola pv. pruni; spread by rain splash and wind",
        "severity": "Medium",
    },

    "Peach - Healthy": {
        "description": (
            "The peach tree displays healthy, lush green foliage with no visible "
            "spots, lesions, or abnormalities. The plant is in a productive stage "
            "with normal leaf structure and coloration."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Apply copper-based dormant sprays before bud swell to prevent bacterial spot",
            "Thin fruit clusters to 15–20 cm apart to improve size and reduce disease pressure",
            "Prune dead wood promptly and sterilise pruning tools",
            "Fertilise with nitrogen in early spring and post-harvest",
            "Irrigate at root level to keep foliage dry",
        ],
    },

    # ── BELL PEPPER ────────────────────────────────────────────────────────────
    "Bell Pepper - Bacterial Spot": {
        "description": (
            "Bacterial spot of pepper is caused by Xanthomonas euvesicatoria and is "
            "one of the most destructive pepper diseases in warm, humid regions. "
            "It affects leaves, stems, and fruit, leading to significant yield losses "
            "and unmarketable produce."
        ),
        "symptoms": [
            "Small water-soaked spots on leaves that enlarge and turn brown",
            "Yellow halo surrounding brown lesions",
            "Defoliation in severe cases exposing fruit to sunscald",
            "Raised, scab-like lesions on fruit surface",
        ],
        "causes": "Bacterium: Xanthomonas euvesicatoria; spread by rain splash and contaminated seed",
        "severity": "High",
    },

    "Bell Pepper - Healthy": {
        "description": (
            "The bell pepper plant appears healthy with vibrant green leaves, "
            "strong stems, and no visible disease or pest damage. The plant "
            "is at an optimal stage for fruit development."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Use certified disease-free seed and resistant varieties",
            "Maintain plant spacing of at least 45 cm to allow airflow",
            "Avoid overhead irrigation; use drip irrigation to reduce foliar wetness",
            "Stake plants to prevent soil contact with lower foliage",
            "Rotate pepper crops with non-solanaceous crops every 2 years",
        ],
    },

    # ── POTATO ─────────────────────────────────────────────────────────────────
    "Potato - Early Blight": {
        "description": (
            "Potato early blight is caused by the fungus Alternaria solani and typically "
            "affects older leaves first, progressing upward. It is favoured by warm "
            "temperatures and wet-dry cycles, commonly appearing mid-season."
        ),
        "symptoms": [
            "Dark brown, circular lesions with concentric rings ('target board' pattern)",
            "Yellow chlorotic tissue surrounding the lesion",
            "Premature yellowing and death of lower leaves",
            "Brown, sunken lesions on potato tubers",
        ],
        "causes": "Fungus: Alternaria solani; spreads by airborne conidia and rain splash",
        "severity": "Medium",
    },

    "Potato - Late Blight": {
        "description": (
            "Potato late blight, caused by the oomycete Phytophthora infestans, was "
            "responsible for the Irish Famine (1845–1852). It remains one of the most "
            "destructive plant diseases globally and can destroy a crop within days "
            "under favourable conditions."
        ),
        "symptoms": [
            "Water-soaked, pale-green to brown lesions on leaf edges and tips",
            "White, cottony sporulation on leaf undersides in humid conditions",
            "Brown to black firm rot on tubers that spreads quickly in storage",
            "Rapid collapse of entire foliage within days under cool, wet conditions",
        ],
        "causes": "Oomycete: Phytophthora infestans; thrives in cool (10–20 °C), wet conditions",
        "severity": "High",
    },

    "Potato - Healthy": {
        "description": (
            "The potato plant is in excellent health with strong, dark-green stems "
            "and leaves showing no spots, lesions, or yellowing. Tuber development "
            "is progressing normally under current growing conditions."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Plant certified, disease-free seed potatoes",
            "Hill soil around stems to prevent tuber greening and reduce blight",
            "Scout fields weekly; remove infected plants immediately",
            "Apply preventive fungicide sprays during high-risk weather",
            "Store harvested tubers in cool, dry, well-ventilated conditions",
        ],
    },

    # ── RASPBERRY ──────────────────────────────────────────────────────────────
    "Raspberry - Healthy": {
        "description": (
            "The raspberry plant is healthy with vibrant, normal foliage and "
            "no signs of disease or pest pressure. Canes are strong and productive."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Remove and destroy old fruiting canes after harvest",
            "Train new canes on trellis wires for support and air circulation",
            "Apply balanced fertiliser with potassium in early spring",
            "Monitor for raspberry cane blight and crown gall regularly",
            "Mulch rows to maintain moisture and suppress weeds",
        ],
    },

    # ── SOYBEAN ────────────────────────────────────────────────────────────────
    "Soybean - Healthy": {
        "description": (
            "The soybean plant shows healthy trifoliate leaves with normal green "
            "colouration and no visible signs of fungal, bacterial, or viral disease."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Inoculate seeds with Bradyrhizobium japonicum before sowing for nitrogen fixation",
            "Maintain proper plant population (25–35 plants/m²)",
            "Rotate with non-legume crops to prevent cyst nematode build-up",
            "Monitor for aphids and soybean looper especially during pod fill",
            "Harvest at 13–14% moisture to minimise field losses",
        ],
    },

    # ── SQUASH ─────────────────────────────────────────────────────────────────
    "Squash - Powdery Mildew": {
        "description": (
            "Powdery mildew on squash is caused primarily by Podosphaera xanthii and "
            "Erysiphe cichoracearum. It is one of the most prevalent cucurbit diseases "
            "and thrives in warm, dry weather with high humidity at night."
        ),
        "symptoms": [
            "White powdery patches on upper leaf surfaces",
            "Yellowing and browning of heavily infected leaves",
            "Defoliation and sun-scalding of fruit in severe cases",
            "Reduced fruit size, sweetness, and shelf life",
        ],
        "causes": "Fungi: Podosphaera xanthii and Erysiphe cichoracearum; spreads by airborne spores",
        "severity": "Medium",
    },

    # ── STRAWBERRY ─────────────────────────────────────────────────────────────
    "Strawberry - Leaf Scorch": {
        "description": (
            "Strawberry leaf scorch is caused by the fungus Diplocarpon earlianum and "
            "is common in wet seasons. Infected plants lose leaves prematurely, "
            "reducing plant vigour and subsequent yields."
        ),
        "symptoms": [
            "Small, irregular purple to reddish-purple spots on leaf surface",
            "Spots enlarge and centres turn tan or grey while margins remain purple",
            "Heavily infected leaves dry out and die ('scorched' appearance)",
            "Reduced runner production and plant vigour",
        ],
        "causes": "Fungus: Diplocarpon earlianum; spread by rain splash during wet, cool conditions",
        "severity": "Medium",
    },

    "Strawberry - Healthy": {
        "description": (
            "The strawberry plant is thriving with bright green, trifoliate leaves "
            "and no visible lesions or abnormal discolouration. The plant "
            "is well-positioned for good fruit production."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Replace strawberry beds every 2–3 years to maintain vigour and disease control",
            "Remove old leaves and runners after harvest to reduce disease carryover",
            "Mulch with straw to keep fruit clean and retain soil moisture",
            "Apply potassium fertiliser before fruiting to improve berry quality",
            "Water in the morning so foliage dries before nightfall",
        ],
    },

    # ── TOMATO ─────────────────────────────────────────────────────────────────
    "Tomato - Bacterial Spot": {
        "description": (
            "Tomato bacterial spot is caused by Xanthomonas vesicatoria and related "
            "species. It is most severe during warm, wet weather and can cause "
            "defoliation and unmarketable fruit, leading to significant economic losses."
        ),
        "symptoms": [
            "Small, water-soaked spots on leaves, turning brown with yellow halos",
            "Lesions may coalesce causing large blighted areas",
            "Raised, scab-like lesions on fruit surface",
            "Defoliation exposes fruit to sunscald",
        ],
        "causes": "Bacterium: Xanthomonas vesicatoria; spread by rain, contaminated tools, infected seed",
        "severity": "High",
    },

    "Tomato - Early Blight": {
        "description": (
            "Tomato early blight is one of the most common tomato diseases worldwide, "
            "caused by Alternaria solani. It primarily attacks older, lower leaves "
            "first and can severely defoliate plants if not managed."
        ),
        "symptoms": [
            "Dark brown spots with concentric rings forming a 'bullseye' pattern",
            "Yellow chlorotic tissue surrounding lesions",
            "Premature yellowing and death of lower leaves moving upward",
            "Stem lesions (collar rot) at soil level on seedlings",
        ],
        "causes": "Fungus: Alternaria solani; thrives in warm (24–29 °C), wet-dry alternating conditions",
        "severity": "Medium",
    },

    "Tomato - Late Blight": {
        "description": (
            "Tomato late blight, caused by Phytophthora infestans, is the same "
            "pathogen responsible for the Irish Potato Famine. It spreads with "
            "alarming speed under cool, wet conditions and can destroy entire fields "
            "within one week."
        ),
        "symptoms": [
            "Large, greasy-looking, pale-green to brown lesions on leaves",
            "White mould on undersides of leaves in humid conditions",
            "Rapid browning and collapse of stems and foliage",
            "Firm, brown rot on green or ripe fruit",
        ],
        "causes": "Oomycete: Phytophthora infestans; spreads rapidly in cool (10–20 °C), wet weather",
        "severity": "High",
    },

    "Tomato - Leaf Mold": {
        "description": (
            "Tomato leaf mold is caused by the fungus Passalora fulva (formerly "
            "Cladosporium fulvum) and is most severe in protected cultivation "
            "(greenhouses, polytunnels) with poor air circulation and high humidity."
        ),
        "symptoms": [
            "Pale-green to yellowish spots on the upper leaf surface",
            "Distinctive olive-green to greyish-brown velvety mould on the underside",
            "Infected leaves wilt and die without dropping",
            "Fruit infection is rare but possible near the stem end",
        ],
        "causes": "Fungus: Passalora fulva; thrives in high humidity (>85%) and temperatures of 22–25 °C",
        "severity": "Medium",
    },

    "Tomato - Septoria Leaf Spot": {
        "description": (
            "Septoria leaf spot is caused by the fungus Septoria lycopersici and is "
            "one of the most destructive foliar diseases of tomato in the eastern US "
            "and tropical regions. It causes progressive defoliation from the bottom "
            "of the plant upward."
        ),
        "symptoms": [
            "Numerous small, circular spots with dark-brown margins and lighter tan-grey centres",
            "Tiny black dots (pycnidia) visible in the centre of older lesions",
            "Progressive yellowing and death of lower leaves moving upward",
            "Does not typically infect fruit directly",
        ],
        "causes": "Fungus: Septoria lycopersici; spreads by rain splash and contact; survives on crop debris",
        "severity": "Medium",
    },

    "Tomato - Spider Mites": {
        "description": (
            "Two-spotted spider mite (Tetranychus urticae) is not a fungal disease "
            "but an arachnid pest causing characteristic bronze stippling on tomato "
            "leaves. Heavy infestations can cause rapid defoliation, especially "
            "in hot, dry conditions."
        ),
        "symptoms": [
            "Fine, pale yellow stippling or bronzing on upper leaf surface",
            "Fine webbing on undersides of leaves and between stems",
            "Leaves become dry, yellow, and drop prematurely",
            "Tiny moving specks (mites) visible on leaf undersides with a hand lens",
        ],
        "causes": "Pest: Tetranychus urticae (Two-spotted spider mite); thrives in hot, dry, dusty conditions",
        "severity": "Medium",
    },

    "Tomato - Target Spot": {
        "description": (
            "Tomato target spot is caused by the fungus Corynespora cassiicola and "
            "can affect leaves, stems, and fruit. It is increasingly important in "
            "tropical and subtropical regions, causing significant yield losses "
            "in severe outbreaks."
        ),
        "symptoms": [
            "Circular spots with concentric rings resembling a target or bullseye",
            "Tan to brown lesions with yellow halos on leaves",
            "Sunken, dark lesions on fruit that may develop mould",
            "Defoliation and reduced fruit quality in heavy infections",
        ],
        "causes": "Fungus: Corynespora cassiicola; favoured by warm, humid conditions",
        "severity": "Medium",
    },

    "Tomato - Yellow Leaf Curl Virus": {
        "description": (
            "Tomato Yellow Leaf Curl Virus (TYLCV) is a Begomovirus transmitted "
            "exclusively by the whitefly Bemisia tabaci. It causes severe stunting "
            "and yield loss with no chemical cure once plants are infected. "
            "Prevention through vector control is essential."
        ),
        "symptoms": [
            "Upward curling and cupping of young leaves",
            "Interveinal yellowing (chlorosis) of leaf margins",
            "Stunted plant growth and reduced leaf size",
            "Flower drop and severely reduced fruit set",
        ],
        "causes": "Virus: Tomato Yellow Leaf Curl Virus (TYLCV); vector: Bemisia tabaci (whitefly)",
        "severity": "High",
    },

    "Tomato - Mosaic Virus": {
        "description": (
            "Tomato Mosaic Virus (ToMV) is one of the most stable and persistent "
            "plant viruses, transmitted mechanically through contaminated tools, "
            "hands, and plant-to-plant contact. Once established in a field, "
            "it is extremely difficult to eradicate."
        ),
        "symptoms": [
            "Alternating light-green and dark-green mosaic pattern on leaves",
            "'Fernleaf' or filiform leaf distortion in young tissue",
            "Blistering and puckering of leaf surface",
            "Fruit may show internal browning and mottled colouration",
        ],
        "causes": "Virus: Tomato Mosaic Virus (ToMV); spreads mechanically and through infected seed",
        "severity": "High",
    },

    "Tomato - Healthy": {
        "description": (
            "The tomato plant is in excellent health with deep-green, vigorous "
            "foliage and no visible disease symptoms. The plant is growing "
            "normally and is on track for a productive harvest."
        ),
        "symptoms": [],
        "causes": "No pathogen detected",
        "severity": "None",
        "best_practices": [
            "Stake or cage plants to keep foliage and fruit off the ground",
            "Use drip irrigation to water at the root zone; avoid wetting foliage",
            "Remove lower leaves to improve air circulation and reduce splash inoculum",
            "Rotate tomatoes with non-solanaceous crops every 2–3 years",
            "Apply balanced fertiliser; avoid excess nitrogen which promotes lush, disease-susceptible growth",
        ],
    },
}


def get_disease_info(class_name: str) -> dict:
    """
    Retrieve disease information for a given class label.

    Parameters
    ----------
    class_name : str
        Full class label, e.g. "Tomato - Early Blight".

    Returns
    -------
    dict
        Disease information dict.  Returns a default 'not found' entry
        if the class is not in the database (should not happen normally).
    """
    return DISEASE_INFO.get(class_name, {
        "description": "Information not available for this class.",
        "symptoms": [],
        "causes": "Unknown",
        "severity": "Unknown",
    })
