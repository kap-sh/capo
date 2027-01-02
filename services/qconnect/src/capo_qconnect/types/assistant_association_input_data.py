"""Generated from Smithy shape ``com.amazonaws.qconnect#AssistantAssociationInputData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.external_bedrock_knowledge_base_config
    import capo_qconnect.types.uuid


class AssistantAssociationInputDataKnowledgeBaseIdMember(TypedDict, closed=True):
    knowledgeBaseId: "capo_qconnect.types.uuid.Uuid"


class AssistantAssociationInputDataExternalBedrockKnowledgeBaseConfigMember(
    TypedDict, closed=True
):
    externalBedrockKnowledgeBaseConfig: "capo_qconnect.types.external_bedrock_knowledge_base_config.ExternalBedrockKnowledgeBaseConfig"


AssistantAssociationInputData: TypeAlias = (
    AssistantAssociationInputDataKnowledgeBaseIdMember
    | AssistantAssociationInputDataExternalBedrockKnowledgeBaseConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AssistantAssociationInputData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AssistantAssociationInputData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "knowledgeBaseId" in value:
        return {"knowledgeBaseId": value["knowledgeBaseId"]}
    elif "externalBedrockKnowledgeBaseConfig" in value:
        import capo_qconnect.types.external_bedrock_knowledge_base_config

        return {
            "externalBedrockKnowledgeBaseConfig": capo_qconnect.types.external_bedrock_knowledge_base_config._serialize_json(
                value["externalBedrockKnowledgeBaseConfig"]
            )
        }
    else:
        raise SerializationError("AssistantAssociationInputData: no variant present")
