from decimal import Decimal
from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APIClient

from api.models import Category, Product


class HealthCheckTests(TestCase):
    def test_health_endpoint(self) -> None:
        client = APIClient()
        response = client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")
        self.assertEqual(response.json()["service"], "django-commerce-api")


class CatalogModelAndSeedTests(TestCase):
    def test_seed_command_is_idempotent(self) -> None:
        call_command("seed_catalog")
        first_cats = Category.objects.count()
        first_prods = Product.objects.count()
        self.assertEqual(first_cats, 3)
        self.assertEqual(first_prods, 4)

        call_command("seed_catalog")
        self.assertEqual(Category.objects.count(), first_cats)
        self.assertEqual(Product.objects.count(), first_prods)

    def test_product_str_and_price(self) -> None:
        cat = Category.objects.create(name="Peripherals", slug="peripherals")
        prod = Product.objects.create(
            category=cat,
            name="Ergonomic Mouse",
            slug="ergonomic-mouse",
            sku="PR-MS-001",
            price=Decimal("64.95"),
            stock=12,
        )
        self.assertEqual(str(cat), "Peripherals")
        self.assertEqual(str(prod), "Ergonomic Mouse (PR-MS-001)")
        self.assertTrue(prod.is_active)
