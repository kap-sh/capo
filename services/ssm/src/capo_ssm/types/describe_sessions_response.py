"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeSessionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.session_list


class DescribeSessionsResponse(TypedDict, closed=True):
    sessions: NotRequired["capo_ssm.types.session_list.SessionList"]
    """<p>A list of sessions meeting the request parameters.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSessionsResponse:
    out: DescribeSessionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Sessions") is not None:
        import capo_ssm.types.session_list

        out["sessions"] = capo_ssm.types.session_list._deserialize_aws_json_1_1(
            data["Sessions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
