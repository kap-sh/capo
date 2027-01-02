"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultTextAreaControlOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.text_area_control_delimiter
    import capo_quicksight.types.text_area_control_display_options


class DefaultTextAreaControlOptions(TypedDict, closed=True):
    delimiter: NotRequired[
        "capo_quicksight.types.text_area_control_delimiter.TextAreaControlDelimiter"
    ]
    """<p>The delimiter that is used to separate the lines in text.</p>"""
    display_options: NotRequired[
        "capo_quicksight.types.text_area_control_display_options.TextAreaControlDisplayOptions"
    ]
    """<p>The display options of a control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultTextAreaControlOptions) -> dict:
    out: dict = {}
    if "delimiter" in value:
        out["Delimiter"] = value["delimiter"]
    if "display_options" in value:
        import capo_quicksight.types.text_area_control_display_options

        out["DisplayOptions"] = (
            capo_quicksight.types.text_area_control_display_options._serialize_json(
                value["display_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultTextAreaControlOptions:
    out: DefaultTextAreaControlOptions = {}  # type: ignore[typeddict-item]
    if data.get("Delimiter") is not None:
        out["delimiter"] = data["Delimiter"]
    if data.get("DisplayOptions") is not None:
        import capo_quicksight.types.text_area_control_display_options

        out["display_options"] = (
            capo_quicksight.types.text_area_control_display_options._deserialize_json(
                data["DisplayOptions"]
            )
        )
    return out
