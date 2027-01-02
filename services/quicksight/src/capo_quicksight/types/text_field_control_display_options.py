"""Generated from Smithy shape ``com.amazonaws.quicksight#TextFieldControlDisplayOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.label_options
    import capo_quicksight.types.sheet_control_info_icon_label_options
    import capo_quicksight.types.text_control_placeholder_options


class TextFieldControlDisplayOptions(TypedDict, closed=True):
    title_options: NotRequired["capo_quicksight.types.label_options.LabelOptions"]
    """<p>The options to configure the title visibility, name, and font size.</p>"""
    placeholder_options: NotRequired[
        "capo_quicksight.types.text_control_placeholder_options.TextControlPlaceholderOptions"
    ]
    """<p>The configuration of the placeholder options in a text field control.</p>"""
    info_icon_label_options: NotRequired[
        "capo_quicksight.types.sheet_control_info_icon_label_options.SheetControlInfoIconLabelOptions"
    ]
    """<p>The configuration of info icon label options.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextFieldControlDisplayOptions) -> dict:
    out: dict = {}
    if "title_options" in value:
        import capo_quicksight.types.label_options

        out["TitleOptions"] = capo_quicksight.types.label_options._serialize_json(
            value["title_options"]
        )
    if "placeholder_options" in value:
        import capo_quicksight.types.text_control_placeholder_options

        out["PlaceholderOptions"] = (
            capo_quicksight.types.text_control_placeholder_options._serialize_json(
                value["placeholder_options"]
            )
        )
    if "info_icon_label_options" in value:
        import capo_quicksight.types.sheet_control_info_icon_label_options

        out["InfoIconLabelOptions"] = (
            capo_quicksight.types.sheet_control_info_icon_label_options._serialize_json(
                value["info_icon_label_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TextFieldControlDisplayOptions:
    out: TextFieldControlDisplayOptions = {}  # type: ignore[typeddict-item]
    if data.get("TitleOptions") is not None:
        import capo_quicksight.types.label_options

        out["title_options"] = capo_quicksight.types.label_options._deserialize_json(
            data["TitleOptions"]
        )
    if data.get("PlaceholderOptions") is not None:
        import capo_quicksight.types.text_control_placeholder_options

        out["placeholder_options"] = (
            capo_quicksight.types.text_control_placeholder_options._deserialize_json(
                data["PlaceholderOptions"]
            )
        )
    if data.get("InfoIconLabelOptions") is not None:
        import capo_quicksight.types.sheet_control_info_icon_label_options

        out["info_icon_label_options"] = (
            capo_quicksight.types.sheet_control_info_icon_label_options._deserialize_json(
                data["InfoIconLabelOptions"]
            )
        )
    return out
