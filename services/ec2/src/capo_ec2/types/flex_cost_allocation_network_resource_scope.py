"""Generated from Smithy shape ``com.amazonaws.ec2#FlexCostAllocationNetworkResourceScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.flex_cost_allocation_network_resource_scope_id_list
    import capo_ec2.types.flex_cost_allocation_network_resource_scope_type


class FlexCostAllocationNetworkResourceScope(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_ec2.types.flex_cost_allocation_network_resource_scope_type.FlexCostAllocationNetworkResourceScopeType"
    ]
    """<p>The type of scope. This parameter is required. Valid values are <code>account</code>, <code>vpc</code>, and <code>subnet</code>.</p>"""
    resource_ids: NotRequired[
        "capo_ec2.types.flex_cost_allocation_network_resource_scope_id_list.FlexCostAllocationNetworkResourceScopeIdList"
    ]
    """<p>The IDs of the resources owned by you that define the scope. You can specify from 1 to 20 IDs. This parameter is required.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FlexCostAllocationNetworkResourceScope,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_type" in value:
        import capo_ec2.types.flex_cost_allocation_network_resource_scope_type

        capo_ec2.types.flex_cost_allocation_network_resource_scope_type._serialize_ec2_query(
            value["resource_type"], pairs, f"{key_prefix}ResourceType"
        )
    if "resource_ids" in value:
        import capo_ec2.types.flex_cost_allocation_network_resource_scope_id_list

        capo_ec2.types.flex_cost_allocation_network_resource_scope_id_list._serialize_ec2_query(
            value["resource_ids"], pairs, f"{key_prefix}ResourceIds"
        )
