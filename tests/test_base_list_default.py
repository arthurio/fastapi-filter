from fastapi_filter.base.filter import BaseFilterModel, FilterDepends


class IntListFilter(BaseFilterModel):
    id__in: list[int] | None = [1, 2]

    class Constants(BaseFilterModel.Constants):
        model = object


def test_list_field_with_non_string_default():
    """FilterDepends must accept a list field whose default contains non-strings."""
    dependency = FilterDepends(IntListFilter)

    parsed = dependency.dependency(id__in="3,4")
    assert parsed.id__in == [3, 4]
    assert dependency.dependency().id__in == [1, 2]
