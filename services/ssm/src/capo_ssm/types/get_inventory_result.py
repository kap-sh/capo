"""Generated from Smithy shape ``com.amazonaws.ssm#GetInventoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_result_entity_list
    import capo_ssm.types.next_token


class GetInventoryResult(TypedDict, closed=True):
    entities: NotRequired[
        "capo_ssm.types.inventory_result_entity_list.InventoryResultEntityList"
    ]
    """<p>Collection of inventory entities such as a collection of managed node inventory. </p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInventoryResult:
    out: GetInventoryResult = {}  # type: ignore[typeddict-item]
    if data.get("Entities") is not None:
        import capo_ssm.types.inventory_result_entity_list

        out["entities"] = (
            capo_ssm.types.inventory_result_entity_list._deserialize_aws_json_1_1(
                data["Entities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
