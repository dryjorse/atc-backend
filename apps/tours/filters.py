import django_filters
from .models import Tour
from .constants import Season, MIN_DURATION_DAYS, MAX_DURATION_DAYS
from common.constants import Region

class TourFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    season = django_filters.ChoiceFilter(
        choices=Season.choices,
        method='filter_season',
        label='Сезон'
    )
    duration = django_filters.ChoiceFilter(
        choices=[(i, i) for i in range(MIN_DURATION_DAYS, MAX_DURATION_DAYS + 1)],
        label='Продолжительность (дней)'
    )
    region = django_filters.ChoiceFilter(
        choices=Region.choices,
        label='Регион'
    )

    def filter_season(self, queryset, name, value):
        return queryset.filter(
            season_start__lte=value,
            season_end__gte=value
        )

    class Meta:
        model = Tour
        fields = ['region', 'duration', 'min_price', 'max_price', 'season']