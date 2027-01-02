"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScanResultsAggregatedByChecksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_check_aggregation_list
    import capo_inspector2.types.next_token


class ListCisScanResultsAggregatedByChecksResponse(TypedDict, closed=True):
    check_aggregations: NotRequired[
        "capo_inspector2.types.cis_check_aggregation_list.CisCheckAggregationList"
    ]
    """<p>The check aggregations.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCisScanResultsAggregatedByChecksResponse:
    out: ListCisScanResultsAggregatedByChecksResponse = {}  # type: ignore[typeddict-item]
    if data.get("checkAggregations") is not None:
        import capo_inspector2.types.cis_check_aggregation_list

        out["check_aggregations"] = (
            capo_inspector2.types.cis_check_aggregation_list._deserialize_json(
                data["checkAggregations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
