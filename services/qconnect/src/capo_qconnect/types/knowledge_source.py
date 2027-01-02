"""Generated from Smithy shape ``com.amazonaws.qconnect#KnowledgeSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.assistant_association_id_list


class KnowledgeSourceAssistantAssociationIdsMember(TypedDict, closed=True):
    assistantAssociationIds: (
        "capo_qconnect.types.assistant_association_id_list.AssistantAssociationIdList"
    )


KnowledgeSource: TypeAlias = (
    KnowledgeSourceAssistantAssociationIdsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"KnowledgeSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "assistantAssociationIds" in value:
        import capo_qconnect.types.assistant_association_id_list

        return {
            "assistantAssociationIds": capo_qconnect.types.assistant_association_id_list._serialize_json(
                value["assistantAssociationIds"]
            )
        }
    else:
        raise SerializationError("KnowledgeSource: no variant present")
