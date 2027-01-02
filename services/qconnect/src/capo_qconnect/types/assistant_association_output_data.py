"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantAssociationOutputData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.external_bedrock_knowledge_base_config
    import capo_qconnect.types.knowledge_base_association_data


class AssistantAssociationOutputDataKnowledgeBaseAssociationMember(
    TypedDict, closed=True
):
    knowledgeBaseAssociation: "capo_qconnect.types.knowledge_base_association_data.KnowledgeBaseAssociationData"


class AssistantAssociationOutputDataExternalBedrockKnowledgeBaseConfigMember(
    TypedDict, closed=True
):
    externalBedrockKnowledgeBaseConfig: "capo_qconnect.types.external_bedrock_knowledge_base_config.ExternalBedrockKnowledgeBaseConfig"


AssistantAssociationOutputData: TypeAlias = (
    AssistantAssociationOutputDataKnowledgeBaseAssociationMember
    | AssistantAssociationOutputDataExternalBedrockKnowledgeBaseConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssistantAssociationOutputData:
    if data.get("knowledgeBaseAssociation") is not None:
        import capo_qconnect.types.knowledge_base_association_data

        return {
            "knowledgeBaseAssociation": capo_qconnect.types.knowledge_base_association_data._deserialize_json(
                data["knowledgeBaseAssociation"]
            )
        }
    elif data.get("externalBedrockKnowledgeBaseConfig") is not None:
        import capo_qconnect.types.external_bedrock_knowledge_base_config

        return {
            "externalBedrockKnowledgeBaseConfig": capo_qconnect.types.external_bedrock_knowledge_base_config._deserialize_json(
                data["externalBedrockKnowledgeBaseConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "AssistantAssociationOutputData: no recognized variant key"
        )
