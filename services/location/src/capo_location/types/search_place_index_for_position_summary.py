"""Generated from Smithy shape ``com.amazonaws.location#SearchPlaceIndexForPositionSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.language_tag
    import capo_location.types.place_index_search_result_limit
    import capo_location.types.position


class SearchPlaceIndexForPositionSummary(TypedDict, closed=True):
    position: "capo_location.types.position.Position"
    """<p>The position specified in the request.</p>"""
    max_results: NotRequired[
        "capo_location.types.place_index_search_result_limit.PlaceIndexSearchResultLimit"
    ]
    """<p>Contains the optional result count limit that is specified in the request.</p> <p>Default value: <code>50</code> </p>"""
    data_source: "str"
    """<p>The geospatial data provider attached to the place index resource specified in the request. Values can be one of the following:</p> <ul> <li> <p>Esri</p> </li> <li> <p>Grab</p> </li> <li> <p>Here</p> </li> </ul> <p>For more information about data providers, see <a href="https://docs.aws.amazon.com/location/previous/developerguide/what-is-data-provider.html">Amazon Location Service data providers</a>.</p>"""
    language: NotRequired["capo_location.types.language_tag.LanguageTag"]
    """<p>The preferred language used to return results. Matches the language in the request. The value is a valid <a href="https://tools.ietf.org/search/bcp47">BCP 47</a> language tag, for example, <code>en</code> for English.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchPlaceIndexForPositionSummary:
    out: SearchPlaceIndexForPositionSummary = {}  # type: ignore[typeddict-item]
    if data.get("Position") is not None:
        import capo_location.types.position

        out["position"] = capo_location.types.position._deserialize_json(
            data["Position"]
        )
    else:
        out["position"] = []
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("DataSource") is not None:
        out["data_source"] = data["DataSource"]
    else:
        out["data_source"] = ""
    if data.get("Language") is not None:
        out["language"] = data["Language"]
    return out


def _redact_sensitive(value: SearchPlaceIndexForPositionSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    return out
