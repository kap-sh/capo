"""Generated from Smithy shape ``com.amazonaws.rds#MemberClusterOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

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
def serialize_query(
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

        capo_rds.types.member_cluster_provisioning_configuration.serialize_query(
            value["provisioning_configuration"],
            pairs,
            f"{key_prefix}ProvisioningConfiguration",
        )


def deserialize_query(el: Element) -> MemberClusterOverride:
    out: MemberClusterOverride = {}  # type: ignore[typeddict-item]
    child_source_db_cluster_resource_id = el.find("SourceDBClusterResourceId")
    if child_source_db_cluster_resource_id is not None:
        out["source_db_cluster_resource_id"] = str(
            child_source_db_cluster_resource_id.text or ""
        )
    else:
        out["source_db_cluster_resource_id"] = ""
    child_db_cluster_identifier = el.find("DBClusterIdentifier")
    if child_db_cluster_identifier is not None:
        out["db_cluster_identifier"] = str(child_db_cluster_identifier.text or "")
    child_provisioning_configuration = el.find("ProvisioningConfiguration")
    if child_provisioning_configuration is not None:
        import capo_rds.types.member_cluster_provisioning_configuration

        out["provisioning_configuration"] = (
            capo_rds.types.member_cluster_provisioning_configuration.deserialize_query(
                child_provisioning_configuration
            )
        )
    return out
