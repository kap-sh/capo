"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeOpsItemsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_summaries
    import capo_ssm.types.string


class DescribeOpsItemsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_ssm.types.string.String"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""
    ops_item_summaries: NotRequired[
        "capo_ssm.types.ops_item_summaries.OpsItemSummaries"
    ]
    """<p>A list of OpsItems.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeOpsItemsResponse:
    out: DescribeOpsItemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("OpsItemSummaries") is not None:
        import capo_ssm.types.ops_item_summaries

        out["ops_item_summaries"] = (
            capo_ssm.types.ops_item_summaries._deserialize_aws_json_1_1(
                data["OpsItemSummaries"]
            )
        )
    return out
