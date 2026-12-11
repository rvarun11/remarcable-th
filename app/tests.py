from django.test import TestCase
from django.urls import reverse

from .models import Category, Product, Tag
from .views import PRODUCTS_PER_PAGE


def add_product(name, description, category, tags):
    product = Product.objects.create(name=name, description=description, category=category)
    product.tags.set(tags)


def names(response):
    """The names of the products listed on the page, in order."""
    return [product.name for product in response.context['page_obj']]


class ProductSearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.audio = Category.objects.create(name='Audio')
        lighting = Category.objects.create(name='Lighting')
        portable = Tag.objects.create(name='portable')
        wireless = Tag.objects.create(name='wireless')
        cls.both_tags = [portable.pk, wireless.pk]

        # trail speaker - matches every filter
        # next three miss one each, desk lamp misses all
        add_product('Trail Speaker', 'A waterproof speaker for hiking.', cls.audio, cls.both_tags)
        add_product('Waterproof Radio', 'A radio for the kitchen.', cls.audio, cls.both_tags)
        add_product('Camp Lantern', 'A Waterproof lantern for the tent.', lighting, cls.both_tags)
        add_product('Shower Speaker', 'A waterproof bathroom speaker.', cls.audio, [portable])
        add_product('Desk Lamp', 'A lamp for the office.', lighting, [wireless])

    def search(self, **params):
        return self.client.get(reverse('app:index'), params)

    def test_search_matches_the_description_only(self):
        response = self.search(q='WATERPROOF')

        self.assertEqual(names(response), ['Camp Lantern', 'Shower Speaker', 'Trail Speaker'])

    def test_category_filter(self):
        response = self.search(category=self.audio.pk)

        self.assertEqual(names(response), ['Shower Speaker', 'Trail Speaker', 'Waterproof Radio'])

    def test_products_must_have_every_selected_tag(self):
        response = self.search(tags=self.both_tags)

        self.assertEqual(names(response), ['Camp Lantern', 'Trail Speaker', 'Waterproof Radio'])

    def test_search_and_filters_combine(self):
        response = self.search(q='waterproof', category=self.audio.pk, tags=self.both_tags)

        self.assertEqual(names(response), ['Trail Speaker'])

    def test_invalid_filter_value_lists_no_products(self):
        response = self.search(q='waterproof', category='nope')

        self.assertEqual(names(response), [])

    def test_next_link_keeps_the_filters(self):
        for number in range(PRODUCTS_PER_PAGE):
            add_product(f'Pool Speaker {number}', 'A waterproof pool speaker.', self.audio, self.both_tags)

        response = self.search(q='waterproof')

        self.assertContains(response, 'href="?q=waterproof&amp;page=2"')

    def test_listing_takes_a_fixed_number_of_queries(self):
        # 2 form choices + count + products + tags
        with self.assertNumQueries(5):
            self.search()
