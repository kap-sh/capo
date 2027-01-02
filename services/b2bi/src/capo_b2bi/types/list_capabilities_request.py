"""Generated from Smithy shape ``com.amazonaws.b2bi#ListCapabilitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.max_results
    import capo_b2bi.types.page_token


class ListCapabilitiesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_b2bi.types.page_token.PageToken"]
    """<p>When additional results are obtained from the command, a <code>NextToken</code> parameter is returned in the output. You can then pass the <code>NextToken</code> parameter in a subsequent command to continue listing additional resources.</p>"""
    max_results: NotRequired["capo_b2bi.types.max_results.MaxResults"]
    """<p>Specifies the maximum number of capabilities to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListCapabilitiesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
