import django_filters

from core.models import Musiqa


class MusiqaFilter(django_filters.FilterSet):
    chiqarilgan_yil = django_filters.NumberFilter(field_name='chiqarilgan_yil' , lookup_expr='year')
    reyting = django_filters.NumberFilter(field_name='reyting' , lookup_expr='gt')

    class Meta:
        model = Musiqa
        fields = ['janr' , 'plus_18']