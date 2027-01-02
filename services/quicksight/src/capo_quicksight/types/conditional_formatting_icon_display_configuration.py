"""Generated from Smithy shape ``com.amazonaws.quicksight#ConditionalFormattingIconDisplayConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.conditional_formatting_icon_display_option


class ConditionalFormattingIconDisplayConfiguration(TypedDict, closed=True):
    icon_display_option: NotRequired[
        "capo_quicksight.types.conditional_formatting_icon_display_option.ConditionalFormattingIconDisplayOption"
    ]
    """<p>Determines the icon display configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionalFormattingIconDisplayConfiguration) -> dict:
    out: dict = {}
    if "icon_display_option" in value:
        import capo_quicksight.types.conditional_formatting_icon_display_option

        out["IconDisplayOption"] = (
            capo_quicksight.types.conditional_formatting_icon_display_option._serialize_json(
                value["icon_display_option"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ConditionalFormattingIconDisplayConfiguration:
    out: ConditionalFormattingIconDisplayConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("IconDisplayOption") is not None:
        import capo_quicksight.types.conditional_formatting_icon_display_option

        out["icon_display_option"] = (
            capo_quicksight.types.conditional_formatting_icon_display_option._deserialize_json(
                data["IconDisplayOption"]
            )
        )
    return out
