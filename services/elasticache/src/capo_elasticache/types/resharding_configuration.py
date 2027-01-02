"""Generated from Smithy shape ``com.amazonaws.elasticache#ReshardingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.allowed_node_group_id
    import capo_elasticache.types.availability_zones_list


class ReshardingConfiguration(TypedDict, closed=True):
    node_group_id: NotRequired[
        "capo_elasticache.types.allowed_node_group_id.AllowedNodeGroupId"
    ]
    """<p>Either the ElastiCache supplied 4-digit id or a user supplied id for the node group these configuration values apply to.</p>"""
    preferred_availability_zones: NotRequired[
        "capo_elasticache.types.availability_zones_list.AvailabilityZonesList"
    ]
    """<p>A list of preferred availability zones for the nodes in this cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReshardingConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "node_group_id" in value:
        pairs.append((f"{key_prefix}NodeGroupId", str(value["node_group_id"])))
    if "preferred_availability_zones" in value:
        import capo_elasticache.types.availability_zones_list

        capo_elasticache.types.availability_zones_list._serialize_query(
            value["preferred_availability_zones"],
            pairs,
            f"{key_prefix}PreferredAvailabilityZones",
        )
