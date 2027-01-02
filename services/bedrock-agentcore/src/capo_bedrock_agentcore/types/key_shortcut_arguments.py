"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#KeyShortcutArguments``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.key_list


class KeyShortcutArguments(TypedDict, closed=True):
    keys: "capo_bedrock_agentcore.types.key_list.KeyList"
    """<p>The key combination to press (for example, <code>["ctrl", "s"]</code>). Maximum 5 keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KeyShortcutArguments) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.key_list

    out["keys"] = capo_bedrock_agentcore.types.key_list._serialize_json(value["keys"])
    return out
