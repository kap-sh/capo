"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultFilterControlConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.control_title_format_text
    import capo_quicksight.types.default_filter_control_options
    import capo_quicksight.types.sheet_control_title


class DefaultFilterControlConfiguration(TypedDict, closed=True):
    title: "capo_quicksight.types.sheet_control_title.SheetControlTitle"
    """<p>The title of the <code>DefaultFilterControlConfiguration</code>. This title is shared by all controls that are tied to this filter.</p>"""
    control_options: "capo_quicksight.types.default_filter_control_options.DefaultFilterControlOptions"
    """<p>The control option for the <code>DefaultFilterControlConfiguration</code>.</p>"""
    control_title_format_text: NotRequired[
        "capo_quicksight.types.control_title_format_text.ControlTitleFormatText"
    ]
    """<p>The title text format configuration for the default filter control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultFilterControlConfiguration) -> dict:
    out: dict = {}
    out["Title"] = value.get("title", "")
    import capo_quicksight.types.default_filter_control_options

    out["ControlOptions"] = (
        capo_quicksight.types.default_filter_control_options._serialize_json(
            value["control_options"]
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


def _deserialize_json(data: dict) -> DefaultFilterControlConfiguration:
    out: DefaultFilterControlConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    else:
        out["title"] = ""
    if data.get("ControlOptions") is not None:
        import capo_quicksight.types.default_filter_control_options

        out["control_options"] = (
            capo_quicksight.types.default_filter_control_options._deserialize_json(
                data["ControlOptions"]
            )
        )
    else:
        raise DeserializationError(
            "DefaultFilterControlConfiguration.control_options required"
        )
    if data.get("ControlTitleFormatText") is not None:
        import capo_quicksight.types.control_title_format_text

        out["control_title_format_text"] = (
            capo_quicksight.types.control_title_format_text._deserialize_json(
                data["ControlTitleFormatText"]
            )
        )
    return out
