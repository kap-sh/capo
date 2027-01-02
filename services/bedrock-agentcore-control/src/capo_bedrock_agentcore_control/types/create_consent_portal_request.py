"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateConsentPortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.consent_portal_description_type
    import capo_bedrock_agentcore_control.types.consent_portal_idp_config
    import capo_bedrock_agentcore_control.types.consent_portal_name_type
    import capo_bedrock_agentcore_control.types.consent_portal_sources
    import capo_bedrock_agentcore_control.types.execution_role_arn_type
    import capo_bedrock_agentcore_control.types.tags_map


class CreateConsentPortalRequest(TypedDict, closed=True):
    execution_role_arn: "capo_bedrock_agentcore_control.types.execution_role_arn_type.ExecutionRoleArnType"
    """<p>The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in its sources.</p>"""
    idp_config: "capo_bedrock_agentcore_control.types.consent_portal_idp_config.ConsentPortalIdpConfig"
    """<p>The identity provider configuration that the consent portal uses to authenticate end users.</p>"""
    name: "capo_bedrock_agentcore_control.types.consent_portal_name_type.ConsentPortalNameType"
    """<p>The name of the consent portal. The name must be unique within your account.</p>"""
    sources: "capo_bedrock_agentcore_control.types.consent_portal_sources.ConsentPortalSources"
    """<p>The resources served by the consent portal. Currently, we only support type <code>agentcore-gateway</code>.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.consent_portal_description_type.ConsentPortalDescriptionType"
    ]
    """<p>The description of the consent portal.</p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to assign to the consent portal. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateConsentPortalRequest) -> dict:
    out: dict = {}
    out["executionRoleArn"] = value["execution_role_arn"]
    import capo_bedrock_agentcore_control.types.consent_portal_idp_config

    out["idpConfig"] = (
        capo_bedrock_agentcore_control.types.consent_portal_idp_config._serialize_json(
            value["idp_config"]
        )
    )
    out["name"] = value["name"]
    import capo_bedrock_agentcore_control.types.consent_portal_sources

    out["sources"] = (
        capo_bedrock_agentcore_control.types.consent_portal_sources._serialize_json(
            value["sources"]
        )
    )
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out
