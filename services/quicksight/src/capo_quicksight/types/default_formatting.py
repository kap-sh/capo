"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultFormatting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.display_format
    import capo_quicksight.types.display_format_options


class DefaultFormatting(TypedDict, closed=True):
    display_format: NotRequired["capo_quicksight.types.display_format.DisplayFormat"]
    """<p>The display format. Valid values for this structure are <code>AUTO</code>, <code>PERCENT</code>, <code>CURRENCY</code>, <code>NUMBER</code>, <code>DATE</code>, and <code>STRING</code>.</p>"""
    display_format_options: NotRequired[
        "capo_quicksight.types.display_format_options.DisplayFormatOptions"
    ]
    """<p>The additional options for display formatting.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultFormatting) -> dict:
    out: dict = {}
    if "display_format" in value:
        import capo_quicksight.types.display_format

        out["DisplayFormat"] = capo_quicksight.types.display_format._serialize_json(
            value["display_format"]
        )
    if "display_format_options" in value:
        import capo_quicksight.types.display_format_options

        out["DisplayFormatOptions"] = (
            capo_quicksight.types.display_format_options._serialize_json(
                value["display_format_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultFormatting:
    out: DefaultFormatting = {}  # type: ignore[typeddict-item]
    if data.get("DisplayFormat") is not None:
        import capo_quicksight.types.display_format

        out["display_format"] = capo_quicksight.types.display_format._deserialize_json(
            data["DisplayFormat"]
        )
    if data.get("DisplayFormatOptions") is not None:
        import capo_quicksight.types.display_format_options

        out["display_format_options"] = (
            capo_quicksight.types.display_format_options._deserialize_json(
                data["DisplayFormatOptions"]
            )
        )
    return out
