"""Generated from Smithy shape ``com.amazonaws.rds#MemberClusterOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_identifier
    import capo_rds.types.db_cluster_resource_id
    import capo_rds.types.member_cluster_provisioning_configuration


class MemberClusterOverride(TypedDict, closed=True):
    source_db_cluster_resource_id: (
        "capo_rds.types.db_cluster_resource_id.DBClusterResourceId"
    )
    """<p>The resource ID of the source DB cluster that these settings apply to.</p>"""
    db_cluster_identifier: NotRequired[
        "capo_rds.types.db_cluster_identifier.DBClusterIdentifier"
    ]
    """<p>The identifier of the DB cluster that is created from the source DB cluster.</p> <p>Default: The identifier of the source DB cluster, followed by a hyphen and the last five characters of the identifier of the restored DB cluster group, in lowercase. If that identifier is already in use, Amazon RDS appends <code>-1</code>, <code>-2</code>, and so on.</p>"""
    provisioning_configuration: NotRequired[
        "capo_rds.types.member_cluster_provisioning_configuration.MemberClusterProvisioningConfiguration"
    ]
    """<p>The settings to use for this DB cluster instead of <code>MemberClusterProvisioningConfiguration</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: MemberClusterOverride, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}SourceDBClusterResourceId",
            str(value["source_db_cluster_resource_id"]),
        )
    )
    if "db_cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
        )
    if "provisioning_configuration" in value:
        import capo_rds.types.member_cluster_provisioning_configuration

        capo_rds.types.member_cluster_provisioning_configuration._serialize_query(
            value["provisioning_configuration"],
            pairs,
            f"{key_prefix}ProvisioningConfiguration",
        )
