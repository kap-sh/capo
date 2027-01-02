"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryAggregator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_aggregator_expression
    import capo_ssm.types.inventory_aggregator_list
    import capo_ssm.types.inventory_group_list


class InventoryAggregator(TypedDict, closed=True):
    expression: NotRequired[
        "capo_ssm.types.inventory_aggregator_expression.InventoryAggregatorExpression"
    ]
    """<p>The inventory type and attribute name for aggregation.</p>"""
    aggregators: NotRequired[
        "capo_ssm.types.inventory_aggregator_list.InventoryAggregatorList"
    ]
    """<p>Nested aggregators to further refine aggregation for an inventory type.</p>"""
    groups: NotRequired["capo_ssm.types.inventory_group_list.InventoryGroupList"]
    """<p>A user-defined set of one or more filters on which to aggregate inventory data. Groups return a count of resources that match and don't match the specified criteria.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryAggregator) -> dict:
    out: dict = {}
    if "expression" in value:
        out["Expression"] = value["expression"]
    if "aggregators" in value:
        import capo_ssm.types.inventory_aggregator_list

        out["Aggregators"] = (
            capo_ssm.types.inventory_aggregator_list._serialize_aws_json_1_1(
                value["aggregators"]
            )
        )
    if "groups" in value:
        import capo_ssm.types.inventory_group_list

        out["Groups"] = capo_ssm.types.inventory_group_list._serialize_aws_json_1_1(
            value["groups"]
        )
    return out
