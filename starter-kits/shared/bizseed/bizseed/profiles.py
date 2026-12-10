"""Profiles for the three fictional businesses used across the course.

Every name, address, number and email here is invented. Email addresses use
the reserved example.test domain so nothing can ever be sent to a real inbox.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ProductSpec:
    name: str
    category: str
    price_cents: int
    cost_cents: int
    reorder_level: int
    weekly_demand: float


@dataclass(frozen=True)
class BusinessProfile:
    slug: str
    name: str
    kind: str
    city: str
    branches: tuple[str, ...]
    sku_prefix: str
    sku_start: int
    payment_terms_days: int
    late_fee_days: int
    late_fee_min_cents: int
    returns_window_days: int
    supplier_names: tuple[str, ...]
    products: tuple[ProductSpec, ...]
    expense_categories: tuple[tuple[str, int, int], ...]
    customer_segments: tuple[str, ...]
    customer_count: int
    b2b_share: float
    extra: dict = field(default_factory=dict)


P = ProductSpec

HARDWARE = BusinessProfile(
    slug="mthembu-hardware",
    name="Mthembu Hardware",
    kind="hardware store",
    city="Durban",
    branches=("Main", "Pinetown"),
    sku_prefix="SKU-",
    sku_start=701,
    payment_terms_days=30,
    late_fee_days=45,
    late_fee_min_cents=100_000,
    returns_window_days=30,
    supplier_names=(
        "Swift Couriers", "Coastal Timber Supply", "Umgeni Paints",
        "Highveld Fasteners", "Bayside Electrical Wholesale",
    ),
    products=(
        P("Cordless drill 18V", "Power tools", 129_900, 84_000, 5, 3.0),
        P("Angle grinder 115mm", "Power tools", 69_900, 43_000, 5, 2.5),
        P("Claw hammer 450g", "Hand tools", 18_900, 9_500, 10, 6.0),
        P("Screwdriver set 12 piece", "Hand tools", 24_900, 13_000, 8, 5.0),
        P("Wood screws 4x40mm box of 200", "Fasteners", 8_900, 3_900, 30, 22.0),
        P("Wall plugs 8mm pack of 100", "Fasteners", 4_900, 1_800, 30, 18.0),
        P("PVA paint white 20L", "Paint", 89_900, 61_000, 6, 4.0),
        P("Enamel paint black 5L", "Paint", 42_900, 27_500, 6, 3.5),
        P("Paint roller 230mm", "Paint", 9_900, 4_200, 15, 9.0),
        P("Pine plank 22x152x2400mm", "Timber", 15_900, 9_800, 40, 25.0),
        P("Shutterply 18mm sheet", "Timber", 54_900, 38_000, 10, 6.0),
        P("Extension cord 10m", "Electrical", 19_900, 11_000, 10, 5.0),
        P("LED bulb 9W pack of 4", "Electrical", 12_900, 6_500, 20, 12.0),
        P("Garden hose 20m", "Garden", 32_900, 19_500, 8, 4.0),
        P("Wheelbarrow 65L", "Garden", 79_900, 52_000, 4, 1.5),
        P("Safety goggles", "Safety", 6_900, 2_800, 15, 7.0),
        P("Work gloves pair", "Safety", 5_900, 2_300, 20, 10.0),
        P("Silicone sealant clear 300ml", "Adhesives", 7_900, 3_600, 20, 11.0),
        P("Cement 50kg", "Building", 11_900, 8_400, 50, 35.0),
        P("Builders sand 40kg bag", "Building", 6_900, 3_900, 40, 20.0),
    ),
    expense_categories=(
        ("Rent", 2_800_000, 2_800_000),
        ("Electricity", 350_000, 650_000),
        ("Fuel", 120_000, 420_000),
        ("Delivery", 80_000, 300_000),
        ("Cleaning", 60_000, 120_000),
        ("Stationery", 15_000, 80_000),
        ("Repairs", 50_000, 400_000),
    ),
    customer_segments=("Retail", "Contractor"),
    customer_count=180,
    b2b_share=0.3,
)

CATERING = BusinessProfile(
    slug="mokoena-catering",
    name="Mokoena Catering",
    kind="catering company",
    city="Johannesburg",
    branches=("Kitchen",),
    sku_prefix="CAT-",
    sku_start=101,
    payment_terms_days=14,
    late_fee_days=30,
    late_fee_min_cents=200_000,
    returns_window_days=0,
    supplier_names=(
        "Jozi Fresh Produce", "Gauteng Meat Traders", "Soweto Bakery Supplies",
        "Rand Packaging", "Swift Couriers",
    ),
    products=(
        P("Breakfast platter for 10", "Platters", 85_000, 41_000, 0, 6.0),
        P("Sandwich platter for 10", "Platters", 65_000, 29_000, 0, 9.0),
        P("Samoosa tray 50 pieces", "Platters", 45_000, 19_000, 0, 7.0),
        P("Chicken curry per head", "Mains", 9_500, 4_100, 0, 60.0),
        P("Beef stew per head", "Mains", 11_000, 5_200, 0, 45.0),
        P("Vegetable lasagne per head", "Mains", 8_500, 3_400, 0, 30.0),
        P("Pap and chakalaka per head", "Sides", 3_500, 1_100, 0, 70.0),
        P("Garden salad per head", "Sides", 3_000, 1_200, 0, 40.0),
        P("Malva pudding per head", "Desserts", 4_000, 1_400, 0, 35.0),
        P("Fruit salad per head", "Desserts", 3_500, 1_600, 0, 25.0),
        P("Disposable cutlery set", "Consumables", 1_200, 450, 200, 150.0),
        P("Serving trays hire", "Hire", 2_500, 0, 0, 20.0),
        P("Chafing dish hire", "Hire", 15_000, 0, 0, 8.0),
        P("Staff hour waiter", "Service", 12_000, 7_500, 0, 40.0),
    ),
    expense_categories=(
        ("Rent", 1_900_000, 1_900_000),
        ("Electricity", 420_000, 780_000),
        ("Gas", 150_000, 380_000),
        ("Fuel", 180_000, 520_000),
        ("Ingredients", 300_000, 1_800_000),
        ("Cleaning", 80_000, 160_000),
        ("Equipment", 50_000, 600_000),
    ),
    customer_segments=("Corporate", "Private event", "School"),
    customer_count=120,
    b2b_share=0.6,
)

CLOTHING = BusinessProfile(
    slug="naidoo-threads",
    name="Naidoo Threads",
    kind="clothing retailer",
    city="Cape Town",
    branches=("Shop", "Online"),
    sku_prefix="NT-",
    sku_start=2001,
    payment_terms_days=0,
    late_fee_days=0,
    late_fee_min_cents=0,
    returns_window_days=14,
    supplier_names=(
        "Western Cape Textiles", "Atlantic Apparel Makers", "Karoo Leather Works",
        "Swift Couriers",
    ),
    products=(
        P("Cotton T-shirt white M", "Tops", 19_900, 8_200, 20, 14.0),
        P("Cotton T-shirt black L", "Tops", 19_900, 8_200, 20, 12.0),
        P("Linen shirt blue M", "Tops", 54_900, 24_000, 8, 4.0),
        P("Denim jeans slim 32", "Bottoms", 69_900, 31_000, 10, 6.0),
        P("Denim jeans straight 34", "Bottoms", 69_900, 31_000, 10, 5.0),
        P("Chino shorts khaki 32", "Bottoms", 39_900, 16_000, 10, 5.0),
        P("Summer dress floral S", "Dresses", 79_900, 33_000, 6, 3.5),
        P("Knit jersey grey M", "Knitwear", 64_900, 27_000, 6, 3.0),
        P("Rain jacket navy L", "Outerwear", 99_900, 46_000, 4, 2.0),
        P("Leather belt brown", "Accessories", 29_900, 11_000, 10, 4.0),
        P("Canvas tote bag", "Accessories", 14_900, 5_200, 15, 6.0),
        P("Sun hat straw", "Accessories", 24_900, 9_500, 8, 3.0),
        P("Sneakers white 8", "Footwear", 89_900, 42_000, 6, 3.0),
        P("Sandals leather 7", "Footwear", 49_900, 21_000, 6, 2.5),
        P("Socks pack of 3", "Accessories", 9_900, 3_300, 25, 12.0),
    ),
    expense_categories=(
        ("Rent", 3_200_000, 3_200_000),
        ("Electricity", 250_000, 450_000),
        ("Online advertising", 200_000, 900_000),
        ("Courier", 150_000, 500_000),
        ("Packaging", 40_000, 160_000),
        ("Cleaning", 50_000, 90_000),
        ("Stationery", 10_000, 60_000),
    ),
    customer_segments=("Walk-in", "Online"),
    customer_count=320,
    b2b_share=0.0,
)

PROFILES: dict[str, BusinessProfile] = {
    "hardware": HARDWARE,
    "catering": CATERING,
    "clothing": CLOTHING,
}

FIRST_NAMES = (
    "Thandi", "Sipho", "Lerato", "Ayesha", "Pieter", "Nomvula", "Kagiso", "Fatima",
    "Johan", "Zanele", "Themba", "Priya", "Mandla", "Anele", "Ruan", "Naledi",
    "Yusuf", "Busisiwe", "Carmen", "Lwazi", "Refilwe", "Deon", "Khanyisile",
    "Mohammed", "Palesa", "Sibusiso", "Megan", "Tshepo", "Nadia", "Vusi",
)
LAST_NAMES = (
    "Dlamini", "Nkosi", "Khumalo", "Botha", "Pillay", "Mokoena", "Van der Merwe",
    "Ndlovu", "Adams", "Mahlangu", "Jacobs", "Govender", "Molefe", "Petersen",
    "Zulu", "Sithole", "Naidoo", "Pretorius", "Mthembu", "Hendricks", "Mabaso",
    "Daniels", "Radebe", "Coetzee", "Shabalala",
)
COMPANY_WORDS = (
    "Builders", "Projects", "Holdings", "Events", "Logistics", "Academy",
    "Properties", "Consulting", "Renovations", "Foods", "Group", "Trust",
)
LANGUAGES = ("en", "en", "en", "en", "af", "zu", "xh", "st")
