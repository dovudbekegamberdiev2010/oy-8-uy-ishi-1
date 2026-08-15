from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView , RetrieveUpdateDestroyAPIView
from core.serializers import MusiqaSerializer
from core.models import Musiqa
from drf_spectacular.utils import extend_schema_view , extend_schema
from django_filters.rest_framework import DjangoFilterBackend
from core.filters import MusiqaFilter
from rest_framework.filters import SearchFilter , OrderingFilter
from rest_framework.pagination import PageNumberPagination
# Create your views here.

class MusiqaPagination(PageNumberPagination):
    page_size = 10
    page_query_param = 'page'
    page_size_query_param = 'size'
    max_page_size = 100


@extend_schema_view(
    get = extend_schema(
        summary='Musiqalarni olish',
        description='Hamma musiqalarni olish',
        tags=['Musiqa']
    ),
    post = extend_schema(
        summary='Musiqa qoshish',
        description='Yangi musiqa qoshish',
        tags=['Musiqa']
    )
)
class MusiqaListCreateAPIView(ListCreateAPIView):
    queryset = Musiqa.objects.all()
    serializer_class = MusiqaSerializer
    filter_backends = [DjangoFilterBackend , SearchFilter , OrderingFilter]
    filterset_class = MusiqaFilter
    search_fields = ['nomi' , 'ijrochi']
    order_fields = ['nomi' , 'chiqarilgan_yil' , 'davomiyligi' , 'reyting']
    pagination_class = MusiqaPagination






@extend_schema_view(
    get = extend_schema(
        summary='Get music',
        description='Musiqni id bo\'yicha olish',
        tags=['Musiqa']
    ),
    put = extend_schema(
        summary='Update music',
        description='musiqa haqidagi barcha malumotlarni yangilash',
        tags=['Musiqa']
    ),
    delete = extend_schema(
        summary='Delete music',
        description='Musiqni Ochirish',
        tags=['Musiqa']
    ),
    patch = extend_schema(
        summary='Update music',
        description='musiqa malumotlarini qisman yangilash',
        tags=['Musiqa']
    )
)
class MusiqaRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Musiqa.objects.all()
    serializer_class = MusiqaSerializer

