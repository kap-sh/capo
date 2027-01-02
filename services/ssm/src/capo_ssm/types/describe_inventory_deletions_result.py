"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeInventoryDeletionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_deletions_list
    import capo_ssm.types.next_token


class DescribeInventoryDeletionsResult(TypedDict, closed=True):
    inventory_deletions: NotRequired[
        "capo_ssm.types.inventory_deletions_list.InventoryDeletionsList"
    ]
    """<p>A list of status items for deleted inventory.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeInventoryDeletionsResult:
    out: DescribeInventoryDeletionsResult = {}  # type: ignore[typeddict-item]
    if data.get("InventoryDeletions") is not None:
        import capo_ssm.types.inventory_deletions_list

        out["inventory_deletions"] = (
            capo_ssm.types.inventory_deletions_list._deserialize_aws_json_1_1(
                data["InventoryDeletions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
