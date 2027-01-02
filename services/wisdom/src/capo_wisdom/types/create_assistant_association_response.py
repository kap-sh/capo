"""Generated from Smithy shape ``com.amazonaws.wisdom#CreateAssistantAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.assistant_association_data


class CreateAssistantAssociationResponse(TypedDict, closed=True):
    assistant_association: NotRequired[
        "capo_wisdom.types.assistant_association_data.AssistantAssociationData"
    ]
    """<p>The assistant association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAssistantAssociationResponse:
    out: CreateAssistantAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("assistantAssociation") is not None:
        import capo_wisdom.types.assistant_association_data

        out["assistant_association"] = (
            capo_wisdom.types.assistant_association_data._deserialize_json(
                data["assistantAssociation"]
            )
        )
    return out
