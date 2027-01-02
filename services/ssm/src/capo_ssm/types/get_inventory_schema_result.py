"""Generated from Smithy shape ``com.amazonaws.ssm#GetInventorySchemaResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_item_schema_result_list
    import capo_ssm.types.next_token


class GetInventorySchemaResult(TypedDict, closed=True):
    schemas: NotRequired[
        "capo_ssm.types.inventory_item_schema_result_list.InventoryItemSchemaResultList"
    ]
    """<p>Inventory schemas returned by the request.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInventorySchemaResult:
    out: GetInventorySchemaResult = {}  # type: ignore[typeddict-item]
    if data.get("Schemas") is not None:
        import capo_ssm.types.inventory_item_schema_result_list

        out["schemas"] = (
            capo_ssm.types.inventory_item_schema_result_list._deserialize_aws_json_1_1(
                data["Schemas"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
