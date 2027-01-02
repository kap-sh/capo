"""Generated from Smithy shape ``com.amazonaws.securityhub#ListFindingAggregatorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.finding_aggregator_list
    import capo_securityhub.types.next_token


class ListFindingAggregatorsResponse(TypedDict, closed=True):
    finding_aggregators: NotRequired[
        "capo_securityhub.types.finding_aggregator_list.FindingAggregatorList"
    ]
    """<p>The list of finding aggregators. This operation currently only returns a single result.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>If there are more results, this is the token to provide in the next call to <code>ListFindingAggregators</code>.</p> <p>This operation currently only returns a single result. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFindingAggregatorsResponse:
    out: ListFindingAggregatorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FindingAggregators") is not None:
        import capo_securityhub.types.finding_aggregator_list

        out["finding_aggregators"] = (
            capo_securityhub.types.finding_aggregator_list._deserialize_json(
                data["FindingAggregators"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
