"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatedBotCategory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.bot_category


class UpdatedBotCategory(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_agent_registry_control.types.bot_category.BotCategory"
    ]
    """<p>The value to set for this field. Omit the wrapper to leave the field unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedBotCategory) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_agent_registry_control.types.bot_category

        out["optionalValue"] = (
            capo_agent_registry_control.types.bot_category._serialize_json(
                value["optional_value"]
            )
        )
    return out
