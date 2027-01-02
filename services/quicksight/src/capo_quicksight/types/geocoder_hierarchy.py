"""Generated from Smithy shape ``com.amazonaws.quicksight#GeocoderHierarchy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.geocoder_hierarchy_city_string
    import capo_quicksight.types.geocoder_hierarchy_country_string
    import capo_quicksight.types.geocoder_hierarchy_county_string
    import capo_quicksight.types.geocoder_hierarchy_post_code_string
    import capo_quicksight.types.geocoder_hierarchy_state_string


class GeocoderHierarchy(TypedDict, closed=True):
    country: NotRequired[
        "capo_quicksight.types.geocoder_hierarchy_country_string.GeocoderHierarchyCountryString"
    ]
    """<p>The country value for the preference hierarchy.</p>"""
    state: NotRequired[
        "capo_quicksight.types.geocoder_hierarchy_state_string.GeocoderHierarchyStateString"
    ]
    """<p>The state/region value for the preference hierarchy.</p>"""
    county: NotRequired[
        "capo_quicksight.types.geocoder_hierarchy_county_string.GeocoderHierarchyCountyString"
    ]
    """<p>The county/district value for the preference hierarchy.</p>"""
    city: NotRequired[
        "capo_quicksight.types.geocoder_hierarchy_city_string.GeocoderHierarchyCityString"
    ]
    """<p>The city value for the preference hierarchy.</p>"""
    post_code: NotRequired[
        "capo_quicksight.types.geocoder_hierarchy_post_code_string.GeocoderHierarchyPostCodeString"
    ]
    """<p>The postcode value for the preference hierarchy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeocoderHierarchy) -> dict:
    out: dict = {}
    if "country" in value:
        out["Country"] = value["country"]
    if "state" in value:
        out["State"] = value["state"]
    if "county" in value:
        out["County"] = value["county"]
    if "city" in value:
        out["City"] = value["city"]
    if "post_code" in value:
        out["PostCode"] = value["post_code"]
    return out


def _deserialize_json(data: dict) -> GeocoderHierarchy:
    out: GeocoderHierarchy = {}  # type: ignore[typeddict-item]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("County") is not None:
        out["county"] = data["County"]
    if data.get("City") is not None:
        out["city"] = data["City"]
    if data.get("PostCode") is not None:
        out["post_code"] = data["PostCode"]
    return out
