"""
recommendation.py
=================
Treatment and prevention recommendation database for AgriGuard AI.

For every plant-disease class (38 total) this module stores actionable
agronomic advice including chemical, organic, and prevention strategies.
Healthy plant entries contain general best-practice reminders instead.

Structure of each entry:
  treatment   – primary recommended management action
  pesticide   – chemical option with active ingredient / example product
  organic     – bio-rational or organic alternative
  prevention  – list of preventive measures

Author  : Saket Raj
Course  : B.Tech AIML
College : BMS College of Engineering
"""

RECOMMENDATIONS = {

    # ── APPLE ──────────────────────────────────────────────────────────────────
    "Apple - Apple Scab": {
        "treatment": (
            "Begin fungicide applications at green tip and continue on a 7–14 day "
            "schedule through the primary infection period (spring). Rake and destroy "
            "fallen leaves to eliminate overwintering spores."
        ),
        "pesticide": (
            "Myclobutanil (Eagle 20EW) or Captan 50 WP. Apply at 7–10 day intervals "
            "during wet spring weather."
        ),
        "organic": (
            "Sulphur dust or wettable sulphur sprays (e.g., Safer Brand Sulphur). "
            "Neem oil (azadirachtin) as a protectant. Compost tea as a biostimulant."
        ),
        "prevention": [
            "Plant scab-resistant apple varieties (e.g., Liberty, Enterprise, Redfree)",
            "Prune trees in late winter to open the canopy and improve drying",
            "Rake and compost fallen leaves each autumn",
            "Apply urea to fallen leaves to speed decomposition of overwintering spores",
            "Use delayed-dormant oil spray to reduce inoculum",
        ],
    },

    "Apple - Black Rot": {
        "treatment": (
            "Remove and destroy mummified fruit and dead wood harbouring the fungus. "
            "Apply fungicides during the growing season, starting from pink bud stage "
            "through petal fall."
        ),
        "pesticide": (
            "Captan 50 WP or Thiophanate-methyl (Topsin-M). Rotate fungicide groups "
            "to prevent resistance development."
        ),
        "organic": (
            "Bordeaux mixture (copper sulphate + hydrated lime) applied in early spring. "
            "Remove infected tissue promptly; no fully organic curative option available."
        ),
        "prevention": [
            "Prune out dead wood and fire-blight strikes during dry weather",
            "Disinfect pruning tools with 70% alcohol between cuts",
            "Remove all mummified fruit from trees and from the ground",
            "Maintain tree vigour through balanced fertilisation",
            "Avoid mechanical injuries to bark that create infection courts",
        ],
    },

    "Apple - Cedar Apple Rust": {
        "treatment": (
            "Apply protective fungicides beginning at pink bud stage and continuing "
            "through early summer. If possible, remove nearby juniper (cedar) hosts "
            "which are required for the fungus to complete its life cycle."
        ),
        "pesticide": (
            "Myclobutanil (Eagle 20EW) or Propiconazole (Banner MAXX). Apply at "
            "10-day intervals from pink bud to 4–5 weeks after petal fall."
        ),
        "organic": (
            "Sulphur-based fungicides as a protectant. Copper hydroxide sprays "
            "offer limited suppression. Removal of cedar host is the most effective "
            "non-chemical strategy."
        ),
        "prevention": [
            "Plant rust-resistant apple varieties (e.g., Freedom, Pristine)",
            "Remove Eastern red cedar trees within 300 m of the orchard where feasible",
            "Begin protective sprays early, before infection occurs",
            "Scout for orange gelatinous galls on cedars in spring as an early warning",
        ],
    },

    "Apple - Healthy": {
        "treatment": "No treatment required. Continue current management practices.",
        "pesticide": "No chemical intervention needed at this time.",
        "organic": "Maintain soil health with compost and organic mulch.",
        "prevention": [
            "Continue regular scouting and record keeping",
            "Maintain balanced nutrition and adequate irrigation",
            "Carry out annual pruning to maintain tree structure",
        ],
    },

    # ── BLUEBERRY ──────────────────────────────────────────────────────────────
    "Blueberry - Healthy": {
        "treatment": "No treatment required. Maintain current cultural practices.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Apply pine bark or peat moss mulch to maintain soil acidity.",
        "prevention": [
            "Test soil pH annually and amend with sulphur if above 5.5",
            "Prune old canes to encourage new productive wood",
            "Monitor for mummy berry and anthracnose during bloom",
        ],
    },

    # ── CHERRY ─────────────────────────────────────────────────────────────────
    "Cherry - Powdery Mildew": {
        "treatment": (
            "Apply fungicides at first sign of disease. Remove and destroy heavily "
            "infected shoots. Improve air circulation by thinning the canopy through "
            "selective pruning."
        ),
        "pesticide": (
            "Myclobutanil or Trifloxystrobin (Flint). Apply at 14-day intervals. "
            "Avoid sulphur products on cherry as they can cause phytotoxicity."
        ),
        "organic": (
            "Potassium bicarbonate (Kaligreen) spray. Neem oil-based products. "
            "Milk spray (1 part milk to 9 parts water) as a mild suppressive option."
        ),
        "prevention": [
            "Plant powdery mildew-resistant cherry varieties where available",
            "Avoid excessive nitrogen fertilisation which promotes lush, susceptible growth",
            "Prune for open canopy structure to reduce humidity",
            "Apply preventive sprays during dry weather before symptoms appear",
        ],
    },

    "Cherry - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Compost application to maintain soil organic matter.",
        "prevention": [
            "Scout regularly for brown rot and cherry leaf spot",
            "Remove and destroy mummified fruit at season end",
            "Apply dormant copper spray before bud break",
        ],
    },

    # ── CORN (MAIZE) ───────────────────────────────────────────────────────────
    "Corn - Cercospora Leaf Spot": {
        "treatment": (
            "Apply foliar fungicides when disease severity is greater than 5% on the "
            "third leaf below the ear leaf or higher at tasselling. Maximise "
            "economic return by protecting the ear leaf and above."
        ),
        "pesticide": (
            "Azoxystrobin (Quadris) or Propiconazole (Tilt 250 EC). Apply at "
            "tassel stage (VT) to silking stage (R1) for best results."
        ),
        "organic": (
            "Trichoderma-based biofungicides (e.g., Trichoderma harzianum). "
            "Copper oxychloride as a protectant spray. Improve crop nutrition "
            "to enhance natural resistance."
        ),
        "prevention": [
            "Plant GLS-resistant hybrids (check seed catalogue disease ratings)",
            "Rotate maize with soybean or other non-host crops",
            "Plough under crop residue after harvest to reduce inoculum",
            "Avoid continuous maize cultivation in the same field",
            "Ensure adequate soil potassium and zinc nutrition",
        ],
    },

    "Corn - Common Rust": {
        "treatment": (
            "Apply fungicides when rust pustules are found on 50% of plants before "
            "tasselling. Fungicide application after tasselling rarely provides "
            "economic benefit unless on susceptible hybrids."
        ),
        "pesticide": (
            "Mancozeb (Dithane M-45) or Propiconazole + Azoxystrobin (Quilt Xcel). "
            "Apply at first sign of rust pustules."
        ),
        "organic": (
            "Neem oil spray (1–2% solution). Baking soda solution (sodium bicarbonate). "
            "Compost tea as a preventive spray to stimulate systemic resistance."
        ),
        "prevention": [
            "Plant rust-resistant hybrids (Rp-gene resistance where available)",
            "Early planting to escape peak spore periods in late summer",
            "Monitor weather forecasts; apply fungicides proactively in rust-conducive years",
            "Maintain balanced crop nutrition, particularly adequate phosphorus",
        ],
    },

    "Corn - Northern Leaf Blight": {
        "treatment": (
            "Apply fungicide when disease is observed on the third leaf below the "
            "ear or higher at tasselling. This is the economic threshold for "
            "fungicide application in NLB management."
        ),
        "pesticide": (
            "Tebuconazole (Folicur) or Azoxystrobin (Quadris). Apply at tasselling "
            "stage for maximum benefit."
        ),
        "organic": (
            "Trichoderma viride soil drench. Copper hydroxide as a foliar protectant. "
            "Biocontrol agents containing Bacillus subtilis."
        ),
        "prevention": [
            "Select NLB-resistant or tolerant hybrid varieties",
            "Rotate with non-host crops (soybean, sunflower, small grains)",
            "Incorporate crop residue by ploughing to reduce airborne spore load",
            "Avoid dense plant populations that restrict airflow",
        ],
    },

    "Corn - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Apply compost or farmyard manure at sowing to build soil health.",
        "prevention": [
            "Continue regular field scouting",
            "Maintain crop rotation schedule",
            "Keep field records for future crop planning",
        ],
    },

    # ── GRAPE ──────────────────────────────────────────────────────────────────
    "Grape - Black Rot": {
        "treatment": (
            "Apply fungicide sprays beginning at early shoot growth (2–4 cm) and "
            "continue through 4–5 weeks after bloom. Remove and destroy all mummified "
            "berries as they are the primary source of overwintering inoculum."
        ),
        "pesticide": (
            "Myclobutanil (Rally 40WSP) or Mancozeb (Dithane M-45). Apply at "
            "7–10 day intervals during high-risk periods."
        ),
        "organic": (
            "Bordeaux mixture (copper sulphate + lime). Sodium bicarbonate spray. "
            "Potassium bicarbonate-based products. Strict sanitation is essential."
        ),
        "prevention": [
            "Remove all mummified fruit and infected canes during dormant pruning",
            "Train vines to an open system (e.g., vertical shoot positioning) for air circulation",
            "Apply preventive sprays starting at 2–4 cm shoot growth each spring",
            "Avoid planting in low-lying areas with poor drainage and air movement",
        ],
    },

    "Grape - Esca (Black Measles)": {
        "treatment": (
            "There is no curative treatment for Esca once vines are infected. "
            "Manage symptom expression through good vine hygiene and avoid "
            "large pruning cuts that create entry points for the pathogen."
        ),
        "pesticide": (
            "No effective pesticide available. Sodium arsenite was formerly used "
            "but is now banned in most countries. Focus on prevention."
        ),
        "organic": (
            "Paint pruning wounds immediately with wound sealant pastes containing "
            "Trichoderma (e.g., Vinevax, Esquive WP). Maintain vine health "
            "through adequate irrigation and nutrition."
        ),
        "prevention": [
            "Make pruning cuts as small as possible to minimise wound surface area",
            "Apply wound sealant with Trichoderma immediately after every pruning cut",
            "Prune in dry weather to reduce spore germination on wounds",
            "Remove and destroy severely affected vines to prevent spread",
            "Avoid replanting grapevines in soil where Esca-infected vines grew",
        ],
    },

    "Grape - Leaf Blight": {
        "treatment": (
            "Apply copper-based fungicides at the first sign of lesions. Remove "
            "infected leaves to reduce inoculum within the vineyard canopy."
        ),
        "pesticide": (
            "Copper oxychloride (50 WP) or Mancozeb + Carbendazim combination. "
            "Apply at 10–14 day intervals during wet weather."
        ),
        "organic": (
            "Bordeaux mixture as a protectant spray. Trichoderma-based biofungicide "
            "as a soil drench to stimulate plant defences."
        ),
        "prevention": [
            "Ensure good canopy management and air circulation",
            "Avoid overhead irrigation",
            "Remove fallen leaves from the vineyard floor regularly",
            "Apply preventive copper sprays during bloom and post-bloom",
        ],
    },

    "Grape - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Compost application and soil amendments to maintain vine nutrition.",
        "prevention": [
            "Maintain regular dormant pruning schedule",
            "Scout weekly during the growing season",
            "Apply preventive copper or sulphur sprays at key phenological stages",
        ],
    },

    # ── ORANGE ─────────────────────────────────────────────────────────────────
    "Orange - Huanglongbing (Citrus Greening)": {
        "treatment": (
            "There is NO cure for HLB. Infected trees should be removed and destroyed "
            "promptly to prevent further spread by the psyllid vector. Focus all "
            "efforts on aggressive psyllid control and planting clean certified material."
        ),
        "pesticide": (
            "For psyllid vector control: Imidacloprid (Admire Pro) as a soil drench "
            "or foliar spray. Thiamethoxam (Actara) as a foliar application. "
            "Follow local regulations on neonicotinoid use near pollinators."
        ),
        "organic": (
            "Kaolin clay particle film as a physical barrier against psyllids. "
            "Reflective mulches to repel psyllids. Release of parasitic wasp "
            "Tamarixia radiata as a biocontrol agent for psyllid management."
        ),
        "prevention": [
            "Purchase only certified disease-free nursery stock from registered sources",
            "Establish psyllid monitoring traps in orchards",
            "Apply systemic insecticide at flush growth (when psyllids lay eggs on new growth)",
            "Report any suspected HLB to local agricultural authorities immediately",
            "Establish buffer zones and coordinate psyllid control with neighbouring growers",
        ],
    },

    # ── PEACH ──────────────────────────────────────────────────────────────────
    "Peach - Bacterial Spot": {
        "treatment": (
            "Apply copper-based bactericides starting at bud swell and continue "
            "at 7–10 day intervals during wet weather. Avoid overhead irrigation "
            "during the growing season to reduce disease spread."
        ),
        "pesticide": (
            "Copper hydroxide (Kocide 3000) or Oxytetracycline (Mycoshield). "
            "Note: Copper may cause phytotoxicity on peach in cool weather — "
            "use low rates in early season."
        ),
        "organic": (
            "Bordeaux mixture at very dilute rates. Approved copper-based "
            "OMRI-listed products. Kaolin clay coating to reduce infection. "
            "Biological agents containing Bacillus subtilis (Serenade)."
        ),
        "prevention": [
            "Plant bacterial spot-resistant varieties (e.g., Contender, Harrow Diamond)",
            "Choose orchard sites with good air drainage and wind flow",
            "Apply copper sprays beginning at bud swell for maximum protection",
            "Remove and destroy infected fruit and twigs during the season",
            "Avoid wounding trees during cultivation operations",
        ],
    },

    "Peach - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Compost tea as a foliar stimulant to maintain tree health.",
        "prevention": [
            "Maintain annual pruning programme",
            "Monitor for peach leaf curl early in spring",
            "Apply dormant copper spray before bud swell",
        ],
    },

    # ── BELL PEPPER ────────────────────────────────────────────────────────────
    "Bell Pepper - Bacterial Spot": {
        "treatment": (
            "Apply copper-based bactericides at first sign of symptoms and repeat "
            "at 7-day intervals during wet weather. Avoid working in pepper fields "
            "when foliage is wet to prevent mechanical spread."
        ),
        "pesticide": (
            "Copper hydroxide (Kocide 3000) + Mancozeb tank mix for enhanced "
            "efficacy. Fixed copper at labelled rates during the growing season."
        ),
        "organic": (
            "OMRI-listed copper products. Bacillus subtilis (Serenade Opti) "
            "as a biobactericide. Avoid overhead irrigation; switch to drip."
        ),
        "prevention": [
            "Use certified disease-free seed; hot-water seed treatment at 50 °C for 25 minutes",
            "Plant resistant varieties (e.g., Aristotle X3R, Heritage)",
            "Practice 2-year crop rotation away from solanaceous crops",
            "Stake and support plants to minimise soil splash",
            "Sanitise transplant trays, tools, and greenhouse surfaces between crops",
        ],
    },

    "Bell Pepper - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Apply vermicompost around the root zone to strengthen plants.",
        "prevention": [
            "Monitor weekly for early signs of bacterial spot",
            "Maintain weed-free field conditions",
            "Keep plants well-watered during fruit set",
        ],
    },

    # ── POTATO ─────────────────────────────────────────────────────────────────
    "Potato - Early Blight": {
        "treatment": (
            "Apply fungicides when lower leaves show first symptoms. Remove "
            "severely infected leaves to slow disease progress. Ensure adequate "
            "soil moisture and nutrition to maintain plant vigour."
        ),
        "pesticide": (
            "Chlorothalonil (Bravo 500) or Mancozeb (Dithane M-45). "
            "Apply at 7–14 day intervals starting from tuber initiation stage."
        ),
        "organic": (
            "Copper oxychloride as a protectant. Bacillus subtilis (Serenade). "
            "Neem oil spray. Compost application to improve plant immunity."
        ),
        "prevention": [
            "Use certified disease-free seed tubers",
            "Avoid water stress by maintaining consistent irrigation",
            "Apply balanced NPK with adequate potassium for disease resistance",
            "Hill soil around plants to prevent tuber infection",
            "Rotate potatoes with cereals or legumes every 2 years",
        ],
    },

    "Potato - Late Blight": {
        "treatment": (
            "At first sign of late blight, apply fungicide immediately. Remove "
            "and bag (do not compost) infected haulm. Under severe infection, "
            "destroy crop and apply desiccant to kill remaining foliage to prevent "
            "tuber infection."
        ),
        "pesticide": (
            "Metalaxyl-M + Mancozeb (Ridomil Gold MZ) or Cymoxanil + Mancozeb "
            "(Curzate M). Apply at 5–7 day intervals during high-risk periods. "
            "Rotate MOA groups to prevent resistance."
        ),
        "organic": (
            "Copper sulphate-based fungicides (Bordeaux mixture) applied "
            "preventively. No effective organic curative treatment — prevention "
            "is critical. OMRI-listed copper products provide moderate suppression."
        ),
        "prevention": [
            "Plant late-blight-resistant varieties (e.g., Sarpo Mira, Defender)",
            "Use certified clean seed tubers with no infected tissue",
            "Monitor blight forecasting services (e.g., BlightWatch, BLITECAST) daily",
            "Avoid overhead irrigation; use furrow or drip irrigation",
            "Destroy volunteer potato plants that serve as green bridges for the pathogen",
        ],
    },

    "Potato - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Apply compost before planting and mulch to retain moisture.",
        "prevention": [
            "Inspect crop weekly and keep scouting records",
            "Apply preventive copper spray at first irrigation in blight-prone areas",
            "Maintain proper hill height to reduce greening",
        ],
    },

    # ── RASPBERRY ──────────────────────────────────────────────────────────────
    "Raspberry - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Compost mulch to maintain soil organic matter.",
        "prevention": [
            "Remove floricanes after harvest to prevent grey mould",
            "Keep row width under 45 cm for good air circulation",
            "Test soil and correct pH to 5.8–6.5",
        ],
    },

    # ── SOYBEAN ────────────────────────────────────────────────────────────────
    "Soybean - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Rhizobium inoculant at sowing for nitrogen fixation.",
        "prevention": [
            "Monitor for soybean rust and aphids throughout the growing season",
            "Maintain crop rotation of at least 2 years between soybean crops",
            "Scout at key growth stages: V3, R1, R3, and R6",
        ],
    },

    # ── SQUASH ─────────────────────────────────────────────────────────────────
    "Squash - Powdery Mildew": {
        "treatment": (
            "Apply fungicides at first sign of white powdery colonies. Remove "
            "heavily infected leaves. Increase plant spacing and improve airflow. "
            "Avoid excessive nitrogen fertilisation."
        ),
        "pesticide": (
            "Myclobutanil (Eagle 20EW) or Triadimefon (Bayleton). Apply at "
            "7–14 day intervals. Rotate between chemical classes to prevent resistance."
        ),
        "organic": (
            "Potassium bicarbonate (Kaligreen) at 3 g/L. Neem oil (2% solution). "
            "Baking soda + horticultural oil spray. Diluted milk spray "
            "(1 part milk: 9 parts water) applied weekly."
        ),
        "prevention": [
            "Choose powdery mildew-resistant squash varieties",
            "Space plants adequately (1.5–2 m between plants) for air circulation",
            "Avoid applying excessive nitrogen fertiliser",
            "Water in the morning so foliage dries during the day",
            "Apply preventive sprays during warm, dry conditions typical of mildew onset",
        ],
    },

    # ── STRAWBERRY ─────────────────────────────────────────────────────────────
    "Strawberry - Leaf Scorch": {
        "treatment": (
            "Remove and destroy infected leaves. Apply fungicide sprays beginning "
            "at the first sign of disease and continue at 10–14 day intervals "
            "during wet weather or when plants are actively growing."
        ),
        "pesticide": (
            "Captan 50 WP or Myclobutanil (Rally). Apply in early spring "
            "and after renovation. Follow pre-harvest intervals strictly."
        ),
        "organic": (
            "Copper octanoate (Cueva). Bacillus subtilis (Serenade Opti). "
            "Remove infected foliage promptly. Renovation mowing after harvest "
            "removes infected tissue and rejuvenates plantings."
        ),
        "prevention": [
            "Plant certified disease-free transplants from reputable nurseries",
            "Mulch rows with straw to prevent rain splash of inoculum",
            "Renovate strawberry beds each year by mowing immediately after harvest",
            "Irrigate with drip tape rather than sprinkler systems",
            "Replace old plantings every 2–3 years to restart clean",
        ],
    },

    "Strawberry - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Foliar seaweed extract spray to support plant immunity.",
        "prevention": [
            "Check for strawberry crown rot (Phytophthora) weekly in wet periods",
            "Remove old leaves and runners after harvest",
            "Apply potassium-rich fertiliser before fruiting for better berry quality",
        ],
    },

    # ── TOMATO ─────────────────────────────────────────────────────────────────
    "Tomato - Bacterial Spot": {
        "treatment": (
            "Apply copper-based bactericides at first sign of symptoms. "
            "Remove severely infected plants or plant parts. Disinfect all "
            "tools with 70% alcohol or 10% bleach solution between plants."
        ),
        "pesticide": (
            "Copper hydroxide (Kocide 3000) or Copper sulphate + Mancozeb "
            "tank mix. Apply at 5–7 day intervals during wet weather."
        ),
        "organic": (
            "Fixed copper (OMRI-listed). Bacillus subtilis (Serenade). "
            "Avoid working in fields when plants are wet to reduce mechanical spread."
        ),
        "prevention": [
            "Use certified disease-free seed; hot-water seed treatment at 50 °C for 25 min",
            "Plant resistant varieties (e.g., Plum Dandy, Fletcher)",
            "Practice 2-year rotation away from solanaceous crops",
            "Install drip irrigation and avoid overhead watering",
            "Sanitise transplant trays and tools between crops",
        ],
    },

    "Tomato - Early Blight": {
        "treatment": (
            "Remove and destroy infected lower leaves at first sign of lesions. "
            "Apply protective fungicides beginning at transplanting or when "
            "weather becomes conducive. Maintain adequate plant nutrition."
        ),
        "pesticide": (
            "Chlorothalonil (Bravo 500) or Mancozeb (Dithane M-45). Apply at "
            "7-day intervals during wet weather. Copper-based fungicides "
            "provide moderate control."
        ),
        "organic": (
            "Copper octanoate (Cueva). Neem oil spray. Bacillus subtilis "
            "(Serenade Opti). Compost tea as a biostimulant spray."
        ),
        "prevention": [
            "Stake plants and remove lower leaves to improve air circulation",
            "Mulch soil to prevent rain splash of soilborne spores",
            "Avoid water stress which increases disease susceptibility",
            "Rotate tomatoes with non-solanaceous crops every 2 years",
            "Apply balanced fertiliser; avoid excess nitrogen",
        ],
    },

    "Tomato - Late Blight": {
        "treatment": (
            "Apply fungicides immediately upon first detection. Remove and bag "
            "infected plant material — do not compost. Under severe infection, "
            "consider destroying the entire crop to prevent spread to neighbours."
        ),
        "pesticide": (
            "Metalaxyl-M + Mancozeb (Ridomil Gold MZ) or Cymoxanil (Curzate). "
            "Apply at 5–7 day intervals. Use systemic and contact fungicides in "
            "alternation to manage resistance."
        ),
        "organic": (
            "Bordeaux mixture applied preventively before infection. Copper "
            "sulphate-based products. No organic curative option is effective "
            "once infection is established — prevention is paramount."
        ),
        "prevention": [
            "Plant blight-tolerant varieties (e.g., Defiant, Mountain Magic, Plum Regal)",
            "Avoid overhead irrigation; use drip systems at all times",
            "Monitor disease forecasting tools during cool, wet periods",
            "Remove and destroy all volunteer tomato plants and infected debris",
            "Apply preventive copper sprays before the rainy season begins",
        ],
    },

    "Tomato - Leaf Mold": {
        "treatment": (
            "Improve greenhouse ventilation to reduce relative humidity below 85%. "
            "Remove infected leaves promptly. Apply fungicides at first sign "
            "of olive-green mould on leaf undersides."
        ),
        "pesticide": (
            "Mancozeb (Dithane M-45) or Chlorothalonil (Bravo 500). "
            "Copper-based fungicides are also effective. Apply at 7–10 day intervals."
        ),
        "organic": (
            "Copper octanoate (OMRI-listed). Potassium bicarbonate. "
            "Bacillus subtilis biofungicide. Maximise ventilation as the primary tool."
        ),
        "prevention": [
            "Install ventilation fans or open vents in greenhouses to reduce humidity",
            "Space plants adequately and prune to maintain canopy openness",
            "Use resistant tomato varieties (e.g., those with Cf-resistance genes)",
            "Avoid wetting foliage during irrigation",
            "Remove plant debris at end of season and disinfect greenhouse surfaces",
        ],
    },

    "Tomato - Septoria Leaf Spot": {
        "treatment": (
            "Remove lower infected leaves as soon as lesions appear. Apply "
            "fungicides on a protective schedule starting early in the season. "
            "Maintain consistent irrigation without wetting foliage."
        ),
        "pesticide": (
            "Chlorothalonil (Bravo 500) or Mancozeb (Dithane M-45). Apply "
            "at 7–10 day intervals. Alternate with Azoxystrobin for resistance management."
        ),
        "organic": (
            "Copper-based fungicides (copper octanoate, copper sulphate). "
            "Bacillus subtilis (Serenade Opti). Remove infected foliage promptly."
        ),
        "prevention": [
            "Mulch soil to prevent rain splash of soilborne spores",
            "Stake plants to keep foliage above the soil",
            "Practice 2-year crop rotation with non-solanaceous crops",
            "Remove and destroy all crop debris after harvest",
            "Avoid overhead irrigation; use drip or furrow irrigation",
        ],
    },

    "Tomato - Spider Mites": {
        "treatment": (
            "Apply miticide sprays, covering the undersides of leaves thoroughly. "
            "Remove heavily infested leaves. Increase relative humidity around "
            "plants (spider mites thrive in hot, dry conditions)."
        ),
        "pesticide": (
            "Abamectin (Agri-Mek) or Bifenazate (Acramite). Rotate MOA classes "
            "to prevent resistance. Repeat at 5–7 day intervals for 2–3 applications."
        ),
        "organic": (
            "Insecticidal soap spray (1–2% solution). Neem oil (2% solution) "
            "applied to leaf undersides. Release predatory mites "
            "(Phytoseiulus persimilis or Neoseiulus californicus) as biocontrol."
        ),
        "prevention": [
            "Monitor for mite activity during hot, dry weather (use 10x hand lens)",
            "Maintain adequate soil moisture; avoid drought stress",
            "Remove and destroy heavily infested plant parts",
            "Avoid broad-spectrum insecticides that kill natural predators",
            "Apply preventive neem oil sprays at the first sign of drought stress",
        ],
    },

    "Tomato - Target Spot": {
        "treatment": (
            "Apply fungicides at first sign of lesions. Remove severely infected "
            "leaves to reduce inoculum load. Improve ventilation in "
            "greenhouse production."
        ),
        "pesticide": (
            "Azoxystrobin (Amistar) or Chlorothalonil (Bravo 500). "
            "Apply at 7–14 day intervals, depending on weather conditions."
        ),
        "organic": (
            "Copper-based fungicides. Bacillus subtilis (Serenade). "
            "Trichoderma harzianum soil drench to boost plant immunity."
        ),
        "prevention": [
            "Maintain good canopy management; remove lower leaves regularly",
            "Avoid excessive nitrogen fertilisation that promotes lush growth",
            "Use drip irrigation to minimise leaf wetness duration",
            "Remove crop debris and infected plant material after harvest",
            "Monitor and act early — target spot spreads quickly under warm, humid conditions",
        ],
    },

    "Tomato - Yellow Leaf Curl Virus": {
        "treatment": (
            "There is NO cure for TYLCV once plants are infected. Remove and "
            "destroy infected plants immediately to prevent further spread. "
            "Focus all efforts on controlling the whitefly vector population."
        ),
        "pesticide": (
            "For whitefly control: Imidacloprid (Admire Pro) as a drench at "
            "transplanting. Spiromesifen (Oberon) or Pyriproxyfen (Knack) as "
            "foliar sprays. Rotate insecticide MOA groups."
        ),
        "organic": (
            "Yellow sticky traps to monitor and mass-trap whiteflies. "
            "Reflective silver mulches to repel whiteflies. Insecticidal soap "
            "or neem oil spray for population suppression. Release "
            "Encarsia formosa as a parasitoid biocontrol agent."
        ),
        "prevention": [
            "Plant TYLCV-resistant tomato varieties (e.g., HM 7882, Tyking)",
            "Use insect-proof nets on nursery beds to raise virus-free transplants",
            "Remove and destroy infected plants early before whitefly populations build",
            "Avoid planting during peak whitefly seasons",
            "Maintain weed-free borders as weeds serve as reservoir hosts",
        ],
    },

    "Tomato - Mosaic Virus": {
        "treatment": (
            "Remove and destroy all infected plants immediately. There is no "
            "cure for mosaic virus. Disinfect tools, hands, and clothing "
            "after handling infected material."
        ),
        "pesticide": (
            "No pesticide can cure viral infections. Focus on preventing "
            "spread through strict hygiene and vector management."
        ),
        "organic": (
            "Wash hands with soap and water before and after handling plants. "
            "Disinfect tools with 10% bleach or 70% alcohol. "
            "Avoid smoking near plants as tobacco can carry ToMV."
        ),
        "prevention": [
            "Use certified virus-free seed from reputable suppliers",
            "Heat-treat seed at 70 °C for 4 days (dry heat) to inactivate virus",
            "Plant resistant varieties with Tm-2 or Tm-22 resistance genes",
            "Wash hands thoroughly before entering the tomato growing area",
            "Do not allow smoking among field workers in tomato areas",
        ],
    },

    "Tomato - Healthy": {
        "treatment": "No treatment required.",
        "pesticide": "No chemical intervention needed.",
        "organic": "Apply seaweed extract foliar spray to support plant immunity.",
        "prevention": [
            "Continue weekly field scouting",
            "Maintain drip irrigation schedule",
            "Apply side-dressing fertiliser at fruit set stage",
        ],
    },
}


def get_recommendation(class_name: str) -> dict:
    """
    Retrieve treatment recommendations for a given class label.

    Parameters
    ----------
    class_name : str
        Full class label, e.g. "Potato - Late Blight".

    Returns
    -------
    dict
        Recommendation dict with treatment, pesticide, organic, and prevention keys.
    """
    return RECOMMENDATIONS.get(class_name, {
        "treatment": "Consult a local agricultural extension officer.",
        "pesticide": "No specific recommendation available.",
        "organic": "No specific recommendation available.",
        "prevention": ["Practice good field hygiene and crop rotation."],
    })
