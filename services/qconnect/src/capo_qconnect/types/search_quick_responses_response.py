"""Generated from Smithy shape ``com.amazonaws.qconnect#SearchQuickResponsesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.quick_response_search_results_list


class SearchQuickResponsesResponse(TypedDict, closed=True):
    results: "capo_qconnect.types.quick_response_search_results_list.QuickResponseSearchResultsList"
    """<p>The results of the quick response search.</p>"""
    next_token: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchQuickResponsesResponse:
    out: SearchQuickResponsesResponse = {}  # type: ignore[typeddict-item]
    if data.get("results") is not None:
        import capo_qconnect.types.quick_response_search_results_list

        out["results"] = (
            capo_qconnect.types.quick_response_search_results_list._deserialize_json(
                data["results"]
            )
        )
    else:
        out["results"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: SearchQuickResponsesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "results" in value:
        import capo_qconnect.types.quick_response_search_results_list

        out["results"] = (
            capo_qconnect.types.quick_response_search_results_list._redact_sensitive(
                value["results"]
            )
        )
    return out
