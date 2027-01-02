"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_filter_key
    import capo_ssm.types.inventory_filter_value_list
    import capo_ssm.types.inventory_query_operator_type


class InventoryFilter(TypedDict, closed=True):
    key: "capo_ssm.types.inventory_filter_key.InventoryFilterKey"
    """<p>The name of the filter key.</p>"""
    values: "capo_ssm.types.inventory_filter_value_list.InventoryFilterValueList"
    """<p>Inventory filter values.</p>"""
    type: NotRequired[
        "capo_ssm.types.inventory_query_operator_type.InventoryQueryOperatorType"
    ]
    """<p>The type of filter.</p> <note> <p>The <code>Exists</code> filter must be used with aggregators. For more information, see <a href="https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory-aggregate.html">Aggregating inventory data</a> in the <i>Amazon Web Services Systems Manager User Guide</i>.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryFilter) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    import capo_ssm.types.inventory_filter_value_list

    out["Values"] = capo_ssm.types.inventory_filter_value_list._serialize_aws_json_1_1(
        value["values"]
    )
    if "type" in value:
        import capo_ssm.types.inventory_query_operator_type

        out["Type"] = (
            capo_ssm.types.inventory_query_operator_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    return out
