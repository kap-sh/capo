"""Generated from Smithy shape ``com.amazonaws.ssm#ListComplianceItemsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_item_list
    import capo_ssm.types.next_token


class ListComplianceItemsResult(TypedDict, closed=True):
    compliance_items: NotRequired[
        "capo_ssm.types.compliance_item_list.ComplianceItemList"
    ]
    """<p>A list of compliance information for the specified resource ID. </p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListComplianceItemsResult:
    out: ListComplianceItemsResult = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceItems") is not None:
        import capo_ssm.types.compliance_item_list

        out["compliance_items"] = (
            capo_ssm.types.compliance_item_list._deserialize_aws_json_1_1(
                data["ComplianceItems"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
