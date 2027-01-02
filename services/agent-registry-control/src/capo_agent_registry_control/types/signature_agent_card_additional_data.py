"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#SignatureAgentCardAdditionalData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.bot_category


class SignatureAgentCardAdditionalData(TypedDict, closed=True):
    category: NotRequired["capo_agent_registry_control.types.bot_category.BotCategory"]
    """<p>The bot category that describes the purpose of the web bot identified by the signature agent card descriptor.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SignatureAgentCardAdditionalData) -> dict:
    out: dict = {}
    if "category" in value:
        import capo_agent_registry_control.types.bot_category

        out["category"] = (
            capo_agent_registry_control.types.bot_category._serialize_json(
                value["category"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SignatureAgentCardAdditionalData:
    out: SignatureAgentCardAdditionalData = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_agent_registry_control.types.bot_category

        out["category"] = (
            capo_agent_registry_control.types.bot_category._deserialize_json(
                data["category"]
            )
        )
    return out
