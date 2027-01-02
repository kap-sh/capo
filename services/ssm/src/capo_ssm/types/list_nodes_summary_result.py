"""Generated from Smithy shape ``com.amazonaws.ssm#ListNodesSummaryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.node_summary_list


class ListNodesSummaryResult(TypedDict, closed=True):
    summary: NotRequired["capo_ssm.types.node_summary_list.NodeSummaryList"]
    """<p>A collection of objects reporting information about your managed nodes, such as the count of nodes by operating system.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListNodesSummaryResult:
    out: ListNodesSummaryResult = {}  # type: ignore[typeddict-item]
    if data.get("Summary") is not None:
        import capo_ssm.types.node_summary_list

        out["summary"] = capo_ssm.types.node_summary_list._deserialize_aws_json_1_1(
            data["Summary"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
