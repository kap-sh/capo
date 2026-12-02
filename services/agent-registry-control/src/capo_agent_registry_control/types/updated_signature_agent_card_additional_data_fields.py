"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedSignatureAgentCardAdditionalDataFields``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.updated_bot_category


class UpdatedSignatureAgentCardAdditionalDataFields(TypedDict, closed=True):
    category: NotRequired[
        "capo_agent_registry_control.types.updated_bot_category.UpdatedBotCategory"
    ]
    """<p>The patch for the bot category field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedSignatureAgentCardAdditionalDataFields) -> dict:
    out: dict = {}
    if "category" in value:
        import capo_agent_registry_control.types.updated_bot_category

        out["category"] = (
            capo_agent_registry_control.types.updated_bot_category.serialize_json(
                value["category"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedSignatureAgentCardAdditionalDataFields:
    out: UpdatedSignatureAgentCardAdditionalDataFields = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_agent_registry_control.types.updated_bot_category

        out["category"] = (
            capo_agent_registry_control.types.updated_bot_category.deserialize_json(
                data["category"]
            )
        )
    return out
