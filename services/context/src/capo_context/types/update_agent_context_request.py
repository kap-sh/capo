"""Generated from Smithy shape ``com.amazonaws.context#UpdateAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.connection_mapping_list
    import capo_context.types.entity_resolution_config
    import capo_context.types.resource_name
    import capo_context.types.trace_analysis_config
    import capo_context.types.trusted_identity_source_list
    import capo_context.types.user_defined_string
    import capo_context.types.workforce_sign_in_config


class UpdateAgentContextRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context to update, by its ID or ARN.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>The new name. If you omit it, the name is unchanged.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>The new description. Absent leaves the description unchanged. An empty string removes it.</p>"""
    connection_mappings: NotRequired[
        "capo_context.types.connection_mapping_list.ConnectionMappingList"
    ]
    """<p>The connection mappings for this agent context, 0–20 entries. If you provide a list, it replaces the stored set: AWS Context removes entries that are not in the list, adds new entries, and overwrites retained entries with exactly the values that you provide, without merging fields. An empty list removes all connection links. If you omit this member, the existing links are unchanged.</p> <p>Each newly referenced connection must exist, be owned by your account, and be <code>ACTIVE</code>. Order is significant. When several connections reach the same AWS Glue Data Catalog table, AWS Context tries the connection mapped first, with its own access, and then the next.</p>"""
    trace_analysis_config: NotRequired[
        "capo_context.types.trace_analysis_config.TraceAnalysisConfig"
    ]
    """<p>Merged into the agent context's trace analysis settings: an absent member leaves its stored value unchanged. <code>status</code> ENABLED requires a role, supplied here or already on the agent context. A role supplied without <code>status</code> requires the agent context's <code>status</code> to read ENABLED.</p>"""
    workforce_sign_in_config: NotRequired[
        "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
    ]
    """<p>Merged into the agent context's workforce sign-in settings: an absent member leaves its stored value unchanged. <code>signInUrl</code> replaces the stored URL and reads ENABLED. <code>status</code> DISABLED removes the stored URL. <code>status</code> ENABLED requires a URL, supplied here or already on the agent context.</p>"""
    entity_resolution_config: NotRequired[
        "capo_context.types.entity_resolution_config.EntityResolutionConfig"
    ]
    """<p>Merged into the agent context's entity resolution settings: an absent member leaves its stored value unchanged.</p>"""
    trusted_identity_sources: NotRequired[
        "capo_context.types.trusted_identity_source_list.TrustedIdentitySourceList"
    ]
    """<p>Identity sources to trust in addition to your account. A present list replaces the stored list, <code>[]</code> clears it so only your account is trusted, and an absent field leaves it unchanged. Order is not significant: a list with the stored entries in another order changes nothing. A change takes effect within about a minute.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateAgentContextRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "connection_mappings" in value:
        import capo_context.types.connection_mapping_list

        out["connectionMappings"] = (
            capo_context.types.connection_mapping_list.serialize_cbor(
                value["connection_mappings"]
            )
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
    if "trusted_identity_sources" in value:
        import capo_context.types.trusted_identity_source_list

        out["trustedIdentitySources"] = (
            capo_context.types.trusted_identity_source_list.serialize_cbor(
                value["trusted_identity_sources"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> UpdateAgentContextRequest:
    out: UpdateAgentContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("connectionMappings") is not None:
        import capo_context.types.connection_mapping_list

        out["connection_mappings"] = (
            capo_context.types.connection_mapping_list.deserialize_cbor(
                data["connectionMappings"]
            )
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
    if data.get("trustedIdentitySources") is not None:
        import capo_context.types.trusted_identity_source_list

        out["trusted_identity_sources"] = (
            capo_context.types.trusted_identity_source_list.deserialize_cbor(
                data["trustedIdentitySources"]
            )
        )
    return out
