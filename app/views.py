from django.core.paginator import Paginator
from django.shortcuts import render

from .forms import ProductSearchForm
from .models import Product

PRODUCTS_PER_PAGE = 10


def index(request):
    """List the products, narrowed by the search and filter form."""
    form = ProductSearchForm(request.GET)
    products = Product.objects.select_related('category').prefetch_related('tags')

    if form.is_valid():
        search = form.cleaned_data['q']
        category = form.cleaned_data['category']
        tags = form.cleaned_data['tags']

        if search:
            products = products.filter(description__icontains=search)
        if category:
            products = products.filter(category=category)

        # all selected tags - AND
        for tag in tags:
            products = products.filter(tags=tag)

        # any of the tags - OR
        # if tags:
        #     products = products.filter(tags__in=tags)

    else:
        products = products.none()

    page = request.GET.get('page')
    page_obj = Paginator(products, PRODUCTS_PER_PAGE).get_page(page)

    return render(request, 'app/index.html', {'form': form, 'page_obj': page_obj})
