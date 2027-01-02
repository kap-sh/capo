"""Generated from Smithy shape ``com.amazonaws.bedrockagent#CreateKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.client_token
    import capo_bedrock_agent.types.description
    import capo_bedrock_agent.types.knowledge_base_configuration
    import capo_bedrock_agent.types.knowledge_base_role_arn
    import capo_bedrock_agent.types.name
    import capo_bedrock_agent.types.storage_configuration
    import capo_bedrock_agent.types.tags_map
    import capo_bedrock_agent.types.trusted_identity_sources
    import capo_bedrock_agent.types.user_context_mode_for_retrieval


class CreateKnowledgeBaseRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_bedrock_agent.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>"""
    name: "capo_bedrock_agent.types.name.Name"
    """<p>A name for the knowledge base.</p>"""
    description: NotRequired["capo_bedrock_agent.types.description.Description"]
    """<p>A description of the knowledge base.</p>"""
    role_arn: "capo_bedrock_agent.types.knowledge_base_role_arn.KnowledgeBaseRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base.</p>"""
    knowledge_base_configuration: "capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration"
    """<p>Contains details about the embeddings model used for the knowledge base.</p>"""
    storage_configuration: NotRequired[
        "capo_bedrock_agent.types.storage_configuration.StorageConfiguration"
    ]
    """<p>Contains details about the configuration of the vector database used for the knowledge base.</p>"""
    user_context_mode_for_retrieval: NotRequired[
        "capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval"
    ]
    """<p>Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base uses <code>API_INPUT_ONLY</code>.</p>"""
    trusted_identity_sources: NotRequired[
        "capo_bedrock_agent.types.trusted_identity_sources.TrustedIdentitySources"
    ]
    """<p>Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.</p> <p>By default, the knowledge base trusts sessions from an identity store or identity provider in your account. Use this list to also trust identity sources in other accounts. The list applies only when <code>userContextModeForRetrieval</code> isn't <code>API_INPUT_ONLY</code>.</p>"""
    tags: NotRequired["capo_bedrock_agent.types.tags_map.TagsMap"]
    """<p>Specify the key-value pairs for the tags that you want to attach to your knowledge base in this object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateKnowledgeBaseRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["roleArn"] = value["role_arn"]
    import capo_bedrock_agent.types.knowledge_base_configuration

    out["knowledgeBaseConfiguration"] = (
        capo_bedrock_agent.types.knowledge_base_configuration._serialize_json(
            value["knowledge_base_configuration"]
        )
    )
    if "storage_configuration" in value:
        import capo_bedrock_agent.types.storage_configuration

        out["storageConfiguration"] = (
            capo_bedrock_agent.types.storage_configuration._serialize_json(
                value["storage_configuration"]
            )
        )
    if "user_context_mode_for_retrieval" in value:
        import capo_bedrock_agent.types.user_context_mode_for_retrieval

        out["userContextModeForRetrieval"] = (
            capo_bedrock_agent.types.user_context_mode_for_retrieval._serialize_json(
                value["user_context_mode_for_retrieval"]
            )
        )
    if "trusted_identity_sources" in value:
        import capo_bedrock_agent.types.trusted_identity_sources

        out["trustedIdentitySources"] = (
            capo_bedrock_agent.types.trusted_identity_sources._serialize_json(
                value["trusted_identity_sources"]
            )
        )
    if "tags" in value:
        import capo_bedrock_agent.types.tags_map

        out["tags"] = capo_bedrock_agent.types.tags_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateKnowledgeBaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "knowledge_base_configuration" in value:
        import capo_bedrock_agent.types.knowledge_base_configuration

        out["knowledge_base_configuration"] = (
            capo_bedrock_agent.types.knowledge_base_configuration._redact_sensitive(
                value["knowledge_base_configuration"]
            )
        )
    if "storage_configuration" in value:
        import capo_bedrock_agent.types.storage_configuration

        out["storage_configuration"] = (
            capo_bedrock_agent.types.storage_configuration._redact_sensitive(
                value["storage_configuration"]
            )
        )
    return out
