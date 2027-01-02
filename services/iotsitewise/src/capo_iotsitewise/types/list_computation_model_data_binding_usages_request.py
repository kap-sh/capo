"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListComputationModelDataBindingUsagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.data_binding_value_filter
    import capo_iotsitewise.types.max_results
    import capo_iotsitewise.types.next_token


class ListComputationModelDataBindingUsagesRequest(TypedDict, closed=True):
    data_binding_value_filter: (
        "capo_iotsitewise.types.data_binding_value_filter.DataBindingValueFilter"
    )
    """<p>A filter used to limit the returned data binding usages based on specific data binding values. You can filter by asset, asset model, asset property, or asset model property to find all computation models using these specific data sources.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token used for the next set of paginated results.</p>"""
    max_results: NotRequired["capo_iotsitewise.types.max_results.MaxResults"]
    """<p>The maximum number of results returned for each paginated request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListComputationModelDataBindingUsagesRequest) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.data_binding_value_filter

    out["dataBindingValueFilter"] = (
        capo_iotsitewise.types.data_binding_value_filter._serialize_json(
            value["data_binding_value_filter"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
