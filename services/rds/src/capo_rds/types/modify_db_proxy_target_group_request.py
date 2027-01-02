"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBProxyTargetGroupRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.connection_pool_configuration
    import capo_rds.types.db_proxy_name
    import capo_rds.types.db_proxy_target_group_name
    import capo_rds.types.string


class ModifyDBProxyTargetGroupRequest(TypedDict, closed=True):
    target_group_name: NotRequired[
        "capo_rds.types.db_proxy_target_group_name.DBProxyTargetGroupName"
    ]
    """<p>The name of the target group to modify.</p>"""
    db_proxy_name: NotRequired["capo_rds.types.db_proxy_name.DBProxyName"]
    """<p>The name of the proxy.</p>"""
    connection_pool_config: NotRequired[
        "capo_rds.types.connection_pool_configuration.ConnectionPoolConfiguration"
    ]
    """<p>The settings that determine the size and behavior of the connection pool for the target group.</p>"""
    new_name: NotRequired["capo_rds.types.string.String"]
    """<p>The new name for the modified <code>DBProxyTarget</code>. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens.</p> <p>You can't rename the <code>default</code> target group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBProxyTargetGroupRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "target_group_name" in value:
        pairs.append((f"{key_prefix}TargetGroupName", str(value["target_group_name"])))
    if "db_proxy_name" in value:
        pairs.append((f"{key_prefix}DBProxyName", str(value["db_proxy_name"])))
    if "connection_pool_config" in value:
        import capo_rds.types.connection_pool_configuration

        capo_rds.types.connection_pool_configuration._serialize_query(
            value["connection_pool_config"], pairs, f"{key_prefix}ConnectionPoolConfig"
        )
    if "new_name" in value:
        pairs.append((f"{key_prefix}NewName", str(value["new_name"])))


def _redact_sensitive(value: ModifyDBProxyTargetGroupRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connection_pool_config" in value:
        import capo_rds.types.connection_pool_configuration

        out["connection_pool_config"] = (
            capo_rds.types.connection_pool_configuration._redact_sensitive(
                value["connection_pool_config"]
            )
        )
    return out
