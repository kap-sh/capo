"""Generated from Smithy shape ``com.amazonaws.pinpoint#OverrideButtonConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.button_action


class OverrideButtonConfiguration(TypedDict, closed=True):
    button_action: NotRequired["capo_pinpoint.types.button_action.ButtonAction"]
    """<p>Action triggered by the button.</p>"""
    link: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>Button destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OverrideButtonConfiguration) -> dict:
    out: dict = {}
    if "button_action" in value:
        import capo_pinpoint.types.button_action

        out["ButtonAction"] = capo_pinpoint.types.button_action._serialize_json(
            value["button_action"]
        )
    if "link" in value:
        out["Link"] = value["link"]
    return out


def _deserialize_json(data: dict) -> OverrideButtonConfiguration:
    out: OverrideButtonConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ButtonAction") is not None:
        import capo_pinpoint.types.button_action

        out["button_action"] = capo_pinpoint.types.button_action._deserialize_json(
            data["ButtonAction"]
        )
    if data.get("Link") is not None:
        out["link"] = data["Link"]
    return out
