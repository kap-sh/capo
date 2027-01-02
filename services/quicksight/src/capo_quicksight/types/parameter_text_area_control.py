"""Generated from Smithy shape ``com.amazonaws.quicksight#ParameterTextAreaControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.control_title_format_text
    import capo_quicksight.types.parameter_name
    import capo_quicksight.types.sheet_control_title
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.text_area_control_delimiter
    import capo_quicksight.types.text_area_control_display_options


class ParameterTextAreaControl(TypedDict, closed=True):
    parameter_control_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the <code>ParameterTextAreaControl</code>.</p>"""
    title: "capo_quicksight.types.sheet_control_title.SheetControlTitle"
    """<p>The title of the <code>ParameterTextAreaControl</code>.</p>"""
    source_parameter_name: "capo_quicksight.types.parameter_name.ParameterName"
    """<p>The source parameter name of the <code>ParameterTextAreaControl</code>.</p>"""
    delimiter: NotRequired[
        "capo_quicksight.types.text_area_control_delimiter.TextAreaControlDelimiter"
    ]
    """<p>The delimiter that is used to separate the lines in text.</p>"""
    display_options: NotRequired[
        "capo_quicksight.types.text_area_control_display_options.TextAreaControlDisplayOptions"
    ]
    """<p>The display options of a control.</p>"""
    control_title_format_text: NotRequired[
        "capo_quicksight.types.control_title_format_text.ControlTitleFormatText"
    ]
    """<p>The title text format configuration for the control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterTextAreaControl) -> dict:
    out: dict = {}
    out["ParameterControlId"] = value["parameter_control_id"]
    out["Title"] = value.get("title", "")
    out["SourceParameterName"] = value["source_parameter_name"]
    if "delimiter" in value:
        out["Delimiter"] = value["delimiter"]
    if "display_options" in value:
        import capo_quicksight.types.text_area_control_display_options

        out["DisplayOptions"] = (
            capo_quicksight.types.text_area_control_display_options._serialize_json(
                value["display_options"]
            )
        )
    if "control_title_format_text" in value:
        import capo_quicksight.types.control_title_format_text

        out["ControlTitleFormatText"] = (
            capo_quicksight.types.control_title_format_text._serialize_json(
                value["control_title_format_text"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ParameterTextAreaControl:
    out: ParameterTextAreaControl = {}  # type: ignore[typeddict-item]
    if data.get("ParameterControlId") is not None:
        out["parameter_control_id"] = data["ParameterControlId"]
    else:
        out["parameter_control_id"] = ""
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    else:
        out["title"] = ""
    if data.get("SourceParameterName") is not None:
        out["source_parameter_name"] = data["SourceParameterName"]
    else:
        out["source_parameter_name"] = ""
    if data.get("Delimiter") is not None:
        out["delimiter"] = data["Delimiter"]
    if data.get("DisplayOptions") is not None:
        import capo_quicksight.types.text_area_control_display_options

        out["display_options"] = (
            capo_quicksight.types.text_area_control_display_options._deserialize_json(
                data["DisplayOptions"]
            )
        )
    if data.get("ControlTitleFormatText") is not None:
        import capo_quicksight.types.control_title_format_text

        out["control_title_format_text"] = (
            capo_quicksight.types.control_title_format_text._deserialize_json(
                data["ControlTitleFormatText"]
            )
        )
    return out
