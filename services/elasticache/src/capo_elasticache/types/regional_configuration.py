"""Generated from Smithy shape ``com.amazonaws.elasticache#RegionalConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.resharding_configuration_list
    import capo_elasticache.types.string


class RegionalConfiguration(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the secondary cluster</p>"""
    replication_group_region: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Amazon region where the cluster is stored</p>"""
    resharding_configuration: NotRequired[
        "capo_elasticache.types.resharding_configuration_list.ReshardingConfigurationList"
    ]
    """<p>A list of <code>PreferredAvailabilityZones</code> objects that specifies the configuration of a node group in the resharded cluster. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RegionalConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "replication_group_region" in value:
        pairs.append(
            (
                f"{key_prefix}ReplicationGroupRegion",
                str(value["replication_group_region"]),
            )
        )
    if "resharding_configuration" in value:
        import capo_elasticache.types.resharding_configuration_list

        capo_elasticache.types.resharding_configuration_list._serialize_query(
            value["resharding_configuration"],
            pairs,
            f"{key_prefix}ReshardingConfiguration",
        )
