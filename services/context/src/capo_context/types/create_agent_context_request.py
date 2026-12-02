"""Generated from Smithy shape ``com.amazonaws.context#CreateAgentContextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.client_token
    import capo_context.types.connection_mapping_list
    import capo_context.types.curation_policy_identifier_list
    import capo_context.types.entity_resolution_config
    import capo_context.types.resource_name
    import capo_context.types.tag_map
    import capo_context.types.trace_analysis_config
    import capo_context.types.trusted_identity_source_list
    import capo_context.types.user_defined_string
    import capo_context.types.workforce_sign_in_config


class CreateAgentContextRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>Client idempotency token. The AWS SDKs generate one when it is absent. An identical request with the same token returns the existing agent context. The same token with a different request returns ValidationException. <code>trustedIdentitySources</code> with the same entries in another order is the same request.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>Optional. The name of the agent context. If you omit it, the name is <code>default</code>. You can change it later with UpdateAgentContext.</p>"""
    description: NotRequired["capo_context.types.user_defined_string.UserDefinedString"]
    """<p>Optional human-readable description of the agent context. An empty string is the same as none.</p>"""
    connection_mappings: (
        "capo_context.types.connection_mapping_list.ConnectionMappingList"
    )
    """<p>The connection mappings for this agent context, up to 20. CreateAgentContext requires at least one: an empty list returns <code>ValidationException</code>. Each entry binds a connection to one or more ontologies, optionally scoped by a data filter, extraction depth, and path segments. Each referenced connection must exist, be owned by your account, and be <code>ACTIVE</code>. Order is significant. When several connections reach the same AWS Glue Data Catalog table, AWS Context tries the connection mapped first, with its own access, and then the next.</p>"""
    trace_analysis_config: NotRequired[
        "capo_context.types.trace_analysis_config.TraceAnalysisConfig"
    ]
    """<p>The agent context's trace analysis settings. Optional. You can change it with UpdateAgentContext.</p>"""
    workforce_sign_in_config: NotRequired[
        "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
    ]
    """<p>Optional workforce sign-in settings. A config with <code>signInUrl</code> turns sign-in on (<code>status</code> defaults to ENABLED). <code>status</code> ENABLED without <code>signInUrl</code> is a ValidationException. You can change it with UpdateAgentContext.</p>"""
    entity_resolution_config: NotRequired[
        "capo_context.types.entity_resolution_config.EntityResolutionConfig"
    ]
    """<p>Optional entity resolution settings. When the config or its <code>status</code> is absent, <code>status</code> reads ENABLED. You can change it with UpdateAgentContext.</p>"""
    trusted_identity_sources: NotRequired[
        "capo_context.types.trusted_identity_source_list.TrustedIdentitySourceList"
    ]
    """<p>Optional identity sources to trust in addition to your account. At most 100 unique entries, each with exactly one member. Order is not significant. An empty list and an absent member are the same value: only your account is trusted. You can change it with UpdateAgentContext.</p>"""
    tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the agent context when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new agent context. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>"""
    curation_policy_ids: NotRequired[
        "capo_context.types.curation_policy_identifier_list.CurationPolicyIdentifierList"
    ]
    """<p>Curation policies to associate with the new agent context, as IDs or ARNs, instead of the default curation policies. If you omit it or the list is empty, AWS Context associates the default curation policies. Each policy must be <code>ACTIVE</code> and owned by your account, and you need <code>context:AssociateCurationPolicy</code> permission on each. AWS Context checks both again on a <code>clientToken</code> retry. If a policy doesn't exist, the request fails with <code>ResourceNotFoundException</code>. If one has been deleted, it fails with <code>ConflictException</code>. Change the policies later with AssociateCurationPolicy and DisassociateCurationPolicy.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateAgentContextRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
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
    if "tags" in value:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    if "curation_policy_ids" in value:
        import capo_context.types.curation_policy_identifier_list

        out["curationPolicyIds"] = (
            capo_context.types.curation_policy_identifier_list.serialize_cbor(
                value["curation_policy_ids"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateAgentContextRequest:
    out: CreateAgentContextRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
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
    else:
        out["connection_mappings"] = []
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
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    if data.get("curationPolicyIds") is not None:
        import capo_context.types.curation_policy_identifier_list

        out["curation_policy_ids"] = (
            capo_context.types.curation_policy_identifier_list.deserialize_cbor(
                data["curationPolicyIds"]
            )
        )
    return out
