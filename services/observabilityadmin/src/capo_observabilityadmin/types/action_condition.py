"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ActionCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.action


class ActionCondition(TypedDict, closed=True):
    action: NotRequired["capo_observabilityadmin.types.action.Action"]
    """<p> The WAF action to match against (ALLOW, BLOCK, COUNT, CAPTCHA, CHALLENGE, EXCLUDED_AS_COUNT). </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActionCondition) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_observabilityadmin.types.action

        out["Action"] = capo_observabilityadmin.types.action._serialize_json(
            value["action"]
        )
    return out


def _deserialize_json(data: dict) -> ActionCondition:
    out: ActionCondition = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_observabilityadmin.types.action

        out["action"] = capo_observabilityadmin.types.action._deserialize_json(
            data["Action"]
        )
    return out
