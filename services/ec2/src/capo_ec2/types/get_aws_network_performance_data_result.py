"""Generated from Smithy shape ``com.amazonaws.ec2#GetAwsNetworkPerformanceDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.data_responses
    import capo_ec2.types.string


class GetAwsNetworkPerformanceDataResult(TypedDict, closed=True):
    data_responses: NotRequired["capo_ec2.types.data_responses.DataResponses"]
    """<p>The list of data responses.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetAwsNetworkPerformanceDataResult:
    out: GetAwsNetworkPerformanceDataResult = {}  # type: ignore[typeddict-item]
    child_data_responses = el.find("dataResponseSet")
    if child_data_responses is not None:
        import capo_ec2.types.data_responses

        out["data_responses"] = capo_ec2.types.data_responses._deserialize_ec2_query(
            child_data_responses
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
