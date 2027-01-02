"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScanResultsAggregatedByTargetResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_target_resource_aggregation_list
    import capo_inspector2.types.next_token


class ListCisScanResultsAggregatedByTargetResourceResponse(TypedDict, closed=True):
    target_resource_aggregations: NotRequired[
        "capo_inspector2.types.cis_target_resource_aggregation_list.CisTargetResourceAggregationList"
    ]
    """<p>The resource aggregations.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ListCisScanResultsAggregatedByTargetResourceResponse:
    out: ListCisScanResultsAggregatedByTargetResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetResourceAggregations") is not None:
        import capo_inspector2.types.cis_target_resource_aggregation_list

        out["target_resource_aggregations"] = (
            capo_inspector2.types.cis_target_resource_aggregation_list._deserialize_json(
                data["targetResourceAggregations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
