from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Product, Review
from .serializers import ProductSerializer, ReviewSerializer


class ProductListAPIView(APIView):

    def get(self, request):
        products = Product.objects.all()

        min_price = request.GET.get('min_price')
        max_price = request.GET.get('max_price')

        if min_price:
            products = products.filter(price__gte=min_price)

        if max_price:
            products = products.filter(price__lte=max_price)

        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class ReviewListAPIView(APIView):

    def get(self, request):
        reviews = Review.objects.all()

        min_rating = request.GET.get('min_rating')
        max_rating = request.GET.get('max_rating')

        if min_rating:
            reviews = reviews.filter(rating__gte=min_rating)

        if max_rating:
            reviews = reviews.filter(rating__lte=max_rating)

        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)