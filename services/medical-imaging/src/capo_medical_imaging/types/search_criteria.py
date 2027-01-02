"""Generated from Smithy shape ``com.amazonaws.medicalimaging#SearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.search_filters
    import capo_medical_imaging.types.sort


class SearchCriteria(TypedDict, closed=True):
    filters: NotRequired["capo_medical_imaging.types.search_filters.SearchFilters"]
    """<p>The filters for the search criteria.</p>"""
    sort: NotRequired["capo_medical_imaging.types.sort.Sort"]
    """<p>The sort input for search criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchCriteria) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_medical_imaging.types.search_filters

        out["filters"] = capo_medical_imaging.types.search_filters._serialize_json(
            value["filters"]
        )
    if "sort" in value:
        import capo_medical_imaging.types.sort

        out["sort"] = capo_medical_imaging.types.sort._serialize_json(value["sort"])
    return out
