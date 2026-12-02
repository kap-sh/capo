"""Generated from Smithy shape ``com.amazonaws.context#CreateAgentContextResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_context.types.agent_context_arn_string
    import capo_context.types.agent_context_id
    import capo_context.types.agent_context_status
    import capo_context.types.connection_mapping_list
    import capo_context.types.encryption_config
    import capo_context.types.entity_resolution_config
    import capo_context.types.mcp_server_url
    import capo_context.types.resource_name
    import capo_context.types.trace_analysis_config
    import capo_context.types.trusted_identity_source_list
    import capo_context.types.user_defined_string
    import capo_context.types.workforce_sign_in_config


class CreateAgentContextResponse(TypedDict, closed=True):
    id: "capo_context.types.agent_context_id.AgentContextId"
    """<p>The agent context's opaque ID.</p>"""
    arn: "capo_context.types.agent_context_arn_string.AgentContextArnString"
    """<p>The ARN of the agent context, in the form <code>arn:&lt;partition&gt;:context:&lt;region&gt;:&lt;account-id&gt;:agent-context/&lt;id&gt;</code>.</p>"""
    name: "capo_context.types.resource_name.ResourceName"
    """<p>The name of the agent context. If you didn't specify a name when you created it, the name is <code>default</code>.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>A human-readable description, if one was set.</p>"""
    status: "capo_context.types.agent_context_status.AgentContextStatus"
    """<p>The agent context's lifecycle status.</p> <p>Valid values:</p> <ul> <li> <p> <code>CREATING</code> - The agent context is being created.</p> </li> <li> <p> <code>ACTIVE</code> - The agent context is ready to use.</p> </li> <li> <p> <code>UPDATING</code> - The agent context is being updated.</p> </li> <li> <p> <code>DELETING</code> - The agent context is being deleted.</p> </li> <li> <p> <code>FAILED</code> - The agent context failed.</p> </li> </ul>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the agent context was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the resource last changed. Equal to <code>createdAt</code> until the first update.</p>"""
    connection_mappings: NotRequired[
        "capo_context.types.connection_mapping_list.ConnectionMappingList"
    ]
    """<p>The agent context's connection mappings.</p>"""
    encryption_config: "capo_context.types.encryption_config.EncryptionConfig"
    """<p>The agent context's encryption settings.</p>"""
    trace_analysis_config: NotRequired[
        "capo_context.types.trace_analysis_config.TraceAnalysisConfig"
    ]
    """<p>The agent context's trace analysis settings.</p>"""
    workforce_sign_in_config: NotRequired[
        "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
    ]
    """<p>How your employees sign in to this agent context's MCP server through your identity provider (workforce sign-in). <code>status</code> reads ENABLED while a sign-in URL is stored, DISABLED otherwise.</p>"""
    entity_resolution_config: NotRequired[
        "capo_context.types.entity_resolution_config.EntityResolutionConfig"
    ]
    """<p>The agent context's entity resolution settings. Populated on every response path that returns the resource.</p>"""
    mcp_server_url: NotRequired["capo_context.types.mcp_server_url.McpServerUrl"]
    """<p>The Model Context Protocol (MCP) server URL to give your employees while workforce sign-in is <code>ENABLED</code>. The URL is the agent context's MCP endpoint, with <code>workforceSignInConfig.signInUrl</code> as its <code>login_hint</code> query parameter and the ID that AWS Context assigns to that sign-in URL as its <code>tenantId</code> query parameter. Absent while workforce sign-in is <code>DISABLED</code>.</p>"""
    trusted_identity_sources: NotRequired[
        "capo_context.types.trusted_identity_source_list.TrustedIdentitySourceList"
    ]
    """<p>Identity sources this agent context trusts in addition to its owner's account. Absent or empty: only the owner's account is trusted.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateAgentContextResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_context.types.agent_context_status

    out["status"] = capo_context.types.agent_context_status.serialize_cbor(
        value["status"]
    )
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "connection_mappings" in value:
        import capo_context.types.connection_mapping_list

        out["connectionMappings"] = (
            capo_context.types.connection_mapping_list.serialize_cbor(
                value["connection_mappings"]
            )
        )
    import capo_context.types.encryption_config

    out["encryptionConfig"] = capo_context.types.encryption_config.serialize_cbor(
        value["encryption_config"]
    )
    if "trace_analysis_config" in value:
        import capo_context.types.trace_analysis_config

        out["traceAnalysisConfig"] = (
            capo_context.types.trace_analysis_config.serialize_cbor(
                value["trace_analysis_config"]
            )
        )
    if "workforce_sign_in_config" in value:
        import capo_context.types.workforce_sign_in_config

        out["workforceSignInConfig"] = (
            capo_context.types.workforce_sign_in_config.serialize_cbor(
                value["workforce_sign_in_config"]
            )
        )
    if "entity_resolution_config" in value:
        import capo_context.types.entity_resolution_config

        out["entityResolutionConfig"] = (
            capo_context.types.entity_resolution_config.serialize_cbor(
                value["entity_resolution_config"]
            )
        )
    if "mcp_server_url" in value:
        out["mcpServerUrl"] = value["mcp_server_url"]
    if "trusted_identity_sources" in value:
        import capo_context.types.trusted_identity_source_list

        out["trustedIdentitySources"] = (
            capo_context.types.trusted_identity_source_list.serialize_cbor(
                value["trusted_identity_sources"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateAgentContextResponse:
    out: CreateAgentContextResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_context.types.agent_context_status

        out["status"] = capo_context.types.agent_context_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.agent_context_status.AgentContextStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("connectionMappings") is not None:
        import capo_context.types.connection_mapping_list

        out["connection_mappings"] = (
            capo_context.types.connection_mapping_list.deserialize_cbor(
                data["connectionMappings"]
            )
        )
    if data.get("encryptionConfig") is not None:
        import capo_context.types.encryption_config

        out["encryption_config"] = (
            capo_context.types.encryption_config.deserialize_cbor(
                data["encryptionConfig"]
            )
        )
    else:
        raise DeserializationError(
            "CreateAgentContextResponse.encryption_config required"
        )
    if data.get("traceAnalysisConfig") is not None:
        import capo_context.types.trace_analysis_config

        out["trace_analysis_config"] = (
            capo_context.types.trace_analysis_config.deserialize_cbor(
                data["traceAnalysisConfig"]
            )
        )
    if data.get("workforceSignInConfig") is not None:
        import capo_context.types.workforce_sign_in_config

        out["workforce_sign_in_config"] = (
            capo_context.types.workforce_sign_in_config.deserialize_cbor(
                data["workforceSignInConfig"]
            )
        )
    if data.get("entityResolutionConfig") is not None:
        import capo_context.types.entity_resolution_config

        out["entity_resolution_config"] = (
            capo_context.types.entity_resolution_config.deserialize_cbor(
                data["entityResolutionConfig"]
            )
        )
    if data.get("mcpServerUrl") is not None:
        out["mcp_server_url"] = data["mcpServerUrl"]
    if data.get("trustedIdentitySources") is not None:
        import capo_context.types.trusted_identity_source_list

        out["trusted_identity_sources"] = (
            capo_context.types.trusted_identity_source_list.deserialize_cbor(
                data["trustedIdentitySources"]
            )
        )
    return out
