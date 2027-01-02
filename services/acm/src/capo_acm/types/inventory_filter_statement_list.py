"""Generated from Smithy shape ``com.amazonaws.acm#InventoryFilterStatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_filter_statement

InventoryFilterStatementList: TypeAlias = list[
    "capo_acm.types.inventory_filter_statement.InventoryFilterStatement"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryFilterStatementList) -> list:
    import capo_acm.types.inventory_filter_statement

    out: list = []
    for item in value:
        out.append(
            capo_acm.types.inventory_filter_statement._serialize_aws_json_1_1(item)
        )
    return out
