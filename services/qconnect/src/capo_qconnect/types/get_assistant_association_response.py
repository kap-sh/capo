"""Generated from Smithy shape ``com.amazonaws.qconnect#GetAssistantAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.assistant_association_data


class GetAssistantAssociationResponse(TypedDict, closed=True):
    assistant_association: NotRequired[
        "capo_qconnect.types.assistant_association_data.AssistantAssociationData"
    ]
    """<p>The assistant association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssistantAssociationResponse:
    out: GetAssistantAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("assistantAssociation") is not None:
        import capo_qconnect.types.assistant_association_data

        out["assistant_association"] = (
            capo_qconnect.types.assistant_association_data._deserialize_json(
                data["assistantAssociation"]
            )
        )
    return out
