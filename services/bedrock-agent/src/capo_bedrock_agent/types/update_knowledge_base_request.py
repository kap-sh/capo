"""Generated from Smithy shape ``com.amazonaws.bedrockagent#UpdateKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.description
    import capo_bedrock_agent.types.id
    import capo_bedrock_agent.types.knowledge_base_configuration
    import capo_bedrock_agent.types.knowledge_base_role_arn
    import capo_bedrock_agent.types.metadata_configurations
    import capo_bedrock_agent.types.name
    import capo_bedrock_agent.types.storage_configuration
    import capo_bedrock_agent.types.trusted_identity_sources
    import capo_bedrock_agent.types.user_context_mode_for_retrieval


class UpdateKnowledgeBaseRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the knowledge base to update.</p>"""
    name: "capo_bedrock_agent.types.name.Name"
    """<p>Specifies a new name for the knowledge base.</p>"""
    description: NotRequired["capo_bedrock_agent.types.description.Description"]
    """<p>Specifies a new description for the knowledge base.</p>"""
    role_arn: "capo_bedrock_agent.types.knowledge_base_role_arn.KnowledgeBaseRoleArn"
    """<p>Specifies a different Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base.</p>"""
    knowledge_base_configuration: "capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration"
    """<p>Specifies the configuration for the embeddings model used for the knowledge base. You must use the same configuration as when the knowledge base was created.</p>"""
    storage_configuration: NotRequired[
        "capo_bedrock_agent.types.storage_configuration.StorageConfiguration"
    ]
    """<p>Specifies the configuration for the vector store used for the knowledge base. You must use the same configuration as when the knowledge base was created.</p>"""
    metadata_configurations: NotRequired[
        "capo_bedrock_agent.types.metadata_configurations.MetadataConfigurations"
    ]
    """<p>Specifies up to 30 custom metadata field configurations for a managed knowledge base.</p> <p>The list that you specify replaces the existing configurations. The update removes any configuration that you leave out, and its field is no longer searchable. An empty list removes all configurations. If you don't specify a list, the existing configurations don't change.</p>"""
    user_context_mode_for_retrieval: NotRequired[
        "capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval"
    ]
    """<p>Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base keeps its current value.</p>"""
    trusted_identity_sources: NotRequired[
        "capo_bedrock_agent.types.trusted_identity_sources.TrustedIdentitySources"
    ]
    """<p>Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.</p> <p>The list that you specify replaces the existing list. To remove all identity sources, specify an empty list. If you don't specify a list, the knowledge base keeps its current identity sources.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateKnowledgeBaseRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["roleArn"] = value["role_arn"]
    import capo_bedrock_agent.types.knowledge_base_configuration

    out["knowledgeBaseConfiguration"] = (
        capo_bedrock_agent.types.knowledge_base_configuration.serialize_json(
            value["knowledge_base_configuration"]
        )
    )
    if "storage_configuration" in value:
        import capo_bedrock_agent.types.storage_configuration

        out["storageConfiguration"] = (
            capo_bedrock_agent.types.storage_configuration.serialize_json(
                value["storage_configuration"]
            )
        )
    if "metadata_configurations" in value:
        import capo_bedrock_agent.types.metadata_configurations

        out["metadataConfigurations"] = (
            capo_bedrock_agent.types.metadata_configurations.serialize_json(
                value["metadata_configurations"]
            )
        )
    if "user_context_mode_for_retrieval" in value:
        import capo_bedrock_agent.types.user_context_mode_for_retrieval

        out["userContextModeForRetrieval"] = (
            capo_bedrock_agent.types.user_context_mode_for_retrieval.serialize_json(
                value["user_context_mode_for_retrieval"]
            )
        )
    if "trusted_identity_sources" in value:
        import capo_bedrock_agent.types.trusted_identity_sources

        out["trustedIdentitySources"] = (
            capo_bedrock_agent.types.trusted_identity_sources.serialize_json(
                value["trusted_identity_sources"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateKnowledgeBaseRequest:
    out: UpdateKnowledgeBaseRequest = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["knowledgeBaseId"]
    else:
        out["knowledge_base_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    if data.get("knowledgeBaseConfiguration") is not None:
        import capo_bedrock_agent.types.knowledge_base_configuration

        out["knowledge_base_configuration"] = (
            capo_bedrock_agent.types.knowledge_base_configuration.deserialize_json(
                data["knowledgeBaseConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateKnowledgeBaseRequest.knowledge_base_configuration required"
        )
    if data.get("storageConfiguration") is not None:
        import capo_bedrock_agent.types.storage_configuration

        out["storage_configuration"] = (
            capo_bedrock_agent.types.storage_configuration.deserialize_json(
                data["storageConfiguration"]
            )
        )
    if data.get("metadataConfigurations") is not None:
        import capo_bedrock_agent.types.metadata_configurations

        out["metadata_configurations"] = (
            capo_bedrock_agent.types.metadata_configurations.deserialize_json(
                data["metadataConfigurations"]
            )
        )
    if data.get("userContextModeForRetrieval") is not None:
        import capo_bedrock_agent.types.user_context_mode_for_retrieval

        out["user_context_mode_for_retrieval"] = (
            capo_bedrock_agent.types.user_context_mode_for_retrieval.deserialize_json(
                data["userContextModeForRetrieval"]
            )
        )
    if data.get("trustedIdentitySources") is not None:
        import capo_bedrock_agent.types.trusted_identity_sources

        out["trusted_identity_sources"] = (
            capo_bedrock_agent.types.trusted_identity_sources.deserialize_json(
                data["trustedIdentitySources"]
            )
        )
    return out


def redact_sensitive(value: UpdateKnowledgeBaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "knowledge_base_configuration" in value:
        import capo_bedrock_agent.types.knowledge_base_configuration

        out["knowledge_base_configuration"] = (
            capo_bedrock_agent.types.knowledge_base_configuration.redact_sensitive(
                value["knowledge_base_configuration"]
            )
        )
    if "storage_configuration" in value:
        import capo_bedrock_agent.types.storage_configuration

        out["storage_configuration"] = (
            capo_bedrock_agent.types.storage_configuration.redact_sensitive(
                value["storage_configuration"]
            )
        )
    if "metadata_configurations" in value:
        import capo_bedrock_agent.types.metadata_configurations

        out["metadata_configurations"] = (
            capo_bedrock_agent.types.metadata_configurations.redact_sensitive(
                value["metadata_configurations"]
            )
        )
    return out
