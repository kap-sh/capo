"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_places.types.country_code_list
    import capo_geo_places.types.geocode_filter_place_type_list


class GeocodeFilter(TypedDict, closed=True):
    include_countries: NotRequired[
        "capo_geo_places.types.country_code_list.CountryCodeList"
    ]
    """<p> A list of countries that all results must be in. Countries are represented by either their alpha-2 or alpha-3 character codes.</p>"""
    include_place_types: NotRequired[
        "capo_geo_places.types.geocode_filter_place_type_list.GeocodeFilterPlaceTypeList"
    ]
    """<p>The included place types.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodeFilter) -> dict:
    out: dict = {}
    if "include_countries" in value:
        import capo_geo_places.types.country_code_list

        out["IncludeCountries"] = (
            capo_geo_places.types.country_code_list._serialize_json(
                value["include_countries"]
            )
        )
    if "include_place_types" in value:
        import capo_geo_places.types.geocode_filter_place_type_list

        out["IncludePlaceTypes"] = (
            capo_geo_places.types.geocode_filter_place_type_list._serialize_json(
                value["include_place_types"]
            )
        )
    return out


def _redact_sensitive(value: GeocodeFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "include_countries" in value:
        import capo_geo_places.types.country_code_list

        out["include_countries"] = (
            capo_geo_places.types.country_code_list._redact_sensitive(
                value["include_countries"]
            )
        )
    if "include_place_types" in value:
        import capo_geo_places.types.geocode_filter_place_type_list

        out["include_place_types"] = (
            capo_geo_places.types.geocode_filter_place_type_list._redact_sensitive(
                value["include_place_types"]
            )
        )
    return out
