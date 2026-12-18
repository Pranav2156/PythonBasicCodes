from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Item, ItemType


class HotelManagementTests(TestCase):
    def setUp(self):
        self.item_type, _ = ItemType.objects.get_or_create(type_name='Main Course')

    def test_root_redirects_to_item_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('item_list'))

    def test_item_list_empty(self):
        response = self.client.get(reverse('item_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No items found.')

    def test_item_create_and_detail(self):
        create_response = self.client.post(
            reverse('item_add'),
            {
                'item_name': 'Paneer Tikka',
                'item_type': self.item_type.id,
                'price': '250.00',
            },
        )
        self.assertRedirects(create_response, reverse('item_list'))
        item = Item.objects.get(item_name='Paneer Tikka')
        self.assertEqual(item.price, Decimal('250.00'))

        list_response = self.client.get(reverse('item_list'))
        self.assertContains(list_response, 'Paneer Tikka')
        self.assertContains(list_response, 'Main Course')

        detail_response = self.client.get(reverse('item_detail', args=[item.id]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Paneer Tikka')
        self.assertContains(detail_response, 'Main Course')
        self.assertContains(detail_response, '250.00')

    def test_item_price_must_be_positive(self):
        for invalid_price in ('0', '-5'):
            response = self.client.post(
                reverse('item_add'),
                {
                    'item_name': 'Paneer Tikka',
                    'item_type': self.item_type.id,
                    'price': invalid_price,
                },
            )
            self.assertEqual(response.status_code, 200)
            self.assertFalse(Item.objects.filter(item_name='Paneer Tikka').exists())
