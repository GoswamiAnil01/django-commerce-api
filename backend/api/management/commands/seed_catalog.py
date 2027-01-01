from decimal import Decimal
from django.core.management.base import BaseCommand

from api.models import Category, Product

SEED_CATEGORIES = [
    {"name": "Electronics", "slug": "electronics", "description": "Audio, monitors, and desk tech."},
    {"name": "Accessories", "slug": "accessories", "description": "Cables, docks, and everyday carry."},
    {"name": "Books", "slug": "books", "description": "Engineering and system design guides."},
]

SEED_PRODUCTS = [
    {
        "category_slug": "electronics",
        "name": "Mechanical Keyboard 75%",
        "slug": "mechanical-keyboard-75",
        "sku": "EL-KB-075",
        "description": "Compact wireless mechanical keyboard with tactile switches.",
        "price": Decimal("119.00"),
        "stock": 24,
    },
    {
        "category_slug": "electronics",
        "name": "Noise-Canceling Studio Headphones",
        "slug": "noise-canceling-studio-headphones",
        "sku": "EL-HP-210",
        "description": "Closed-back over-ear headphones tuned for long coding sessions.",
        "price": Decimal("189.50"),
        "stock": 15,
    },
    {
        "category_slug": "accessories",
        "name": "USB-C 8-in-1 Hub",
        "slug": "usb-c-8-in-1-hub",
        "sku": "AC-HB-008",
        "description": "4K HDMI, Gigabit Ethernet, SD reader, and 100W PD passthrough.",
        "price": Decimal("49.99"),
        "stock": 40,
    },
    {
        "category_slug": "books",
        "name": "Designing Scalable APIs",
        "slug": "designing-scalable-apis",
        "sku": "BK-API-101",
        "description": "Practical handbook for REST, pagination, idempotency, and testing.",
        "price": Decimal("34.00"),
        "stock": 18,
    },
]


class Command(BaseCommand):
    help = "Idempotently seed sample e-commerce categories and products."

    def handle(self, *args: object, **options: object) -> None:
        categories: dict[str, Category] = {}
        cat_created = 0
        for item in SEED_CATEGORIES:
            cat, created = Category.objects.get_or_create(
                slug=item["slug"],
                defaults={
                    "name": item["name"],
                    "description": item["description"],
                },
            )
            categories[cat.slug] = cat
            if created:
                cat_created += 1

        prod_created = 0
        for item in SEED_PRODUCTS:
            _, created = Product.objects.get_or_create(
                sku=item["sku"],
                defaults={
                    "category": categories[item["category_slug"]],
                    "name": item["name"],
                    "slug": item["slug"],
                    "description": item["description"],
                    "price": item["price"],
                    "stock": item["stock"],
                },
            )
            if created:
                prod_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {cat_created} new categories, {prod_created} new products."
            )
        )
