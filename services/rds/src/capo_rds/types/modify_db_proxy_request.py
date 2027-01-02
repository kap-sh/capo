"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBProxyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.arn
    import capo_rds.types.boolean_optional
    import capo_rds.types.db_proxy_name
    import capo_rds.types.default_auth_scheme
    import capo_rds.types.integer_optional
    import capo_rds.types.string_list
    import capo_rds.types.user_auth_config_list


class ModifyDBProxyRequest(TypedDict, closed=True):
    db_proxy_name: NotRequired["capo_rds.types.db_proxy_name.DBProxyName"]
    """<p>The identifier for the <code>DBProxy</code> to modify.</p>"""
    new_db_proxy_name: NotRequired["capo_rds.types.db_proxy_name.DBProxyName"]
    """<p>The new identifier for the <code>DBProxy</code>. An identifier must begin with a letter and must contain only ASCII letters, digits, and hyphens; it can't end with a hyphen or contain two consecutive hyphens.</p>"""
    default_auth_scheme: NotRequired[
        "capo_rds.types.default_auth_scheme.DefaultAuthScheme"
    ]
    """<p>The default authentication scheme that the proxy uses for client connections to the proxy and connections from the proxy to the underlying database. Valid values are <code>NONE</code> and <code>IAM_AUTH</code>. When set to <code>IAM_AUTH</code>, the proxy uses end-to-end IAM authentication to connect to the database.</p>"""
    auth: NotRequired["capo_rds.types.user_auth_config_list.UserAuthConfigList"]
    """<p>The new authentication settings for the <code>DBProxy</code>.</p>"""
    require_tls: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Whether Transport Layer Security (TLS) encryption is required for connections to the proxy. By enabling this setting, you can enforce encrypted TLS connections to the proxy, even if the associated database doesn't use TLS.</p>"""
    idle_client_timeout: NotRequired["capo_rds.types.integer_optional.IntegerOptional"]
    """<p>The number of seconds that a connection to the proxy can be inactive before the proxy disconnects it. You can set this value higher or lower than the connection timeout limit for the associated database.</p>"""
    debug_logging: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether the proxy logs detailed connection and query information. When you enable <code>DebugLogging</code>, the proxy captures connection details and connection pool behavior from your queries. Debug logging increases CloudWatch costs and can impact proxy performance. Enable this option only when you need to troubleshoot connection or performance issues.</p>"""
    role_arn: NotRequired["capo_rds.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the proxy uses to access secrets in Amazon Web Services Secrets Manager.</p>"""
    security_groups: NotRequired["capo_rds.types.string_list.StringList"]
    """<p>The new list of security groups for the <code>DBProxy</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyDBProxyRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_proxy_name" in value:
        pairs.append((f"{key_prefix}DBProxyName", str(value["db_proxy_name"])))
    if "new_db_proxy_name" in value:
        pairs.append((f"{key_prefix}NewDBProxyName", str(value["new_db_proxy_name"])))
    if "default_auth_scheme" in value:
        import capo_rds.types.default_auth_scheme

        capo_rds.types.default_auth_scheme._serialize_query(
            value["default_auth_scheme"], pairs, f"{key_prefix}DefaultAuthScheme"
        )
    if "auth" in value:
        import capo_rds.types.user_auth_config_list

        capo_rds.types.user_auth_config_list._serialize_query(
            value["auth"], pairs, f"{key_prefix}Auth"
        )
    if "require_tls" in value:
        pairs.append(
            (f"{key_prefix}RequireTLS", "true" if value["require_tls"] else "false")
        )
    if "idle_client_timeout" in value:
        pairs.append(
            (f"{key_prefix}IdleClientTimeout", str(value["idle_client_timeout"]))
        )
    if "debug_logging" in value:
        pairs.append(
            (f"{key_prefix}DebugLogging", "true" if value["debug_logging"] else "false")
        )
    if "role_arn" in value:
        pairs.append((f"{key_prefix}RoleArn", str(value["role_arn"])))
    if "security_groups" in value:
        import capo_rds.types.string_list

        capo_rds.types.string_list._serialize_query(
            value["security_groups"], pairs, f"{key_prefix}SecurityGroups"
        )
