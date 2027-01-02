"""Generated from Smithy shape ``com.amazonaws.rds#DeregisterDBProxyTargetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_name
    import capo_rds.types.db_proxy_target_group_name
    import capo_rds.types.string_list


class DeregisterDBProxyTargetsRequest(TypedDict, closed=True):
    db_proxy_name: NotRequired["capo_rds.types.db_proxy_name.DBProxyName"]
    """<p>The identifier of the <code>DBProxy</code> that is associated with the <code>DBProxyTargetGroup</code>.</p>"""
    target_group_name: NotRequired[
        "capo_rds.types.db_proxy_target_group_name.DBProxyTargetGroupName"
    ]
    """<p>The identifier of the <code>DBProxyTargetGroup</code>.</p>"""
    db_instance_identifiers: NotRequired["capo_rds.types.string_list.StringList"]
    """<p>One or more DB instance identifiers.</p>"""
    db_cluster_identifiers: NotRequired["capo_rds.types.string_list.StringList"]
    """<p>One or more DB cluster identifiers.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeregisterDBProxyTargetsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_proxy_name" in value:
        pairs.append((f"{key_prefix}DBProxyName", str(value["db_proxy_name"])))
    if "target_group_name" in value:
        pairs.append((f"{key_prefix}TargetGroupName", str(value["target_group_name"])))
    if "db_instance_identifiers" in value:
        import capo_rds.types.string_list

        capo_rds.types.string_list._serialize_query(
            value["db_instance_identifiers"],
            pairs,
            f"{key_prefix}DBInstanceIdentifiers",
        )
    if "db_cluster_identifiers" in value:
        import capo_rds.types.string_list

        capo_rds.types.string_list._serialize_query(
            value["db_cluster_identifiers"], pairs, f"{key_prefix}DBClusterIdentifiers"
        )
