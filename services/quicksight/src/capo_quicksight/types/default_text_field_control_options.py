"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultTextFieldControlOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.text_field_control_display_options


class DefaultTextFieldControlOptions(TypedDict, closed=True):
    display_options: NotRequired[
        "capo_quicksight.types.text_field_control_display_options.TextFieldControlDisplayOptions"
    ]
    """<p>The display options of a control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultTextFieldControlOptions) -> dict:
    out: dict = {}
    if "display_options" in value:
        import capo_quicksight.types.text_field_control_display_options

        out["DisplayOptions"] = (
            capo_quicksight.types.text_field_control_display_options._serialize_json(
                value["display_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultTextFieldControlOptions:
    out: DefaultTextFieldControlOptions = {}  # type: ignore[typeddict-item]
    if data.get("DisplayOptions") is not None:
        import capo_quicksight.types.text_field_control_display_options

        out["display_options"] = (
            capo_quicksight.types.text_field_control_display_options._deserialize_json(
                data["DisplayOptions"]
            )
        )
    return out
