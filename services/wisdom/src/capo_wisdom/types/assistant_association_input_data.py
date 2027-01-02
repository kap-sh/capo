"""Generated from Smithy shape ``com.amazonaws.wisdom#AssistantAssociationInputData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_wisdom.errors import SerializationError
from capo_wisdom.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_wisdom.types.uuid


class AssistantAssociationInputDataKnowledgeBaseIdMember(TypedDict, closed=True):
    knowledgeBaseId: "capo_wisdom.types.uuid.Uuid"


AssistantAssociationInputData: TypeAlias = (
    AssistantAssociationInputDataKnowledgeBaseIdMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AssistantAssociationInputData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AssistantAssociationInputData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "knowledgeBaseId" in value:
        return {"knowledgeBaseId": value["knowledgeBaseId"]}
    else:
        raise SerializationError("AssistantAssociationInputData: no variant present")
