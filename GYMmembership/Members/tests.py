from django.test import TestCase
from django.urls import reverse

from .models import Member, MembershipType


class GymMembershipTests(TestCase):
    def setUp(self):
        self.membership_type = MembershipType.objects.create(type_name='Premium')

    def test_root_redirects_to_member_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('member_list'))

    def test_member_list_empty(self):
        response = self.client.get(reverse('member_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No members found.')

    def test_member_create_and_detail(self):
        create_response = self.client.post(
            reverse('member_add'),
            {
                'name': 'Alex',
                'age': 25,
                'city': 'Pune',
                'membership': self.membership_type.id,
            },
        )
        self.assertRedirects(create_response, reverse('member_list'))
        member = Member.objects.get(name='Alex')
        self.assertEqual(member.age, 25)

        list_response = self.client.get(reverse('member_list'))
        self.assertContains(list_response, 'Alex')
        self.assertContains(list_response, 'Premium')

        detail_response = self.client.get(reverse('member_detail', args=[member.id]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Alex')
        self.assertContains(detail_response, '25')
        self.assertContains(detail_response, 'Pune')
        self.assertContains(detail_response, 'Premium')

    def test_member_age_must_be_positive(self):
        response = self.client.post(
            reverse('member_add'),
            {
                'name': 'Alex',
                'age': 0,
                'city': 'Pune',
                'membership': self.membership_type.id,
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Member.objects.filter(name='Alex').exists())
