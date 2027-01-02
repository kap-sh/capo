"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListRouterOutputsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_filter_list


class ListRouterOutputsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of router outputs to return in the response.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used to retrieve the next page of results.</p>"""
    filters: NotRequired[
        "capo_mediaconnect.types.router_output_filter_list.RouterOutputFilterList"
    ]
    """<p>The filters to apply when retrieving the list of router outputs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRouterOutputsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_mediaconnect.types.router_output_filter_list

        out["filters"] = (
            capo_mediaconnect.types.router_output_filter_list._serialize_json(
                value["filters"]
            )
        )
    return out
