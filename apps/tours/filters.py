import django_filters
from .models import Tour

class TourFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    season = django_filters.NumberFilter(method='filter_season', label='Сезон')

    def filter_season(self, queryset, name, value):
        return queryset.filter(
            season_start__lte=value,
            season_end__gte=value
        )

    class Meta:
        model = Tour
        fields = ['region', 'duration', 'min_price', 'max_price', 'season']