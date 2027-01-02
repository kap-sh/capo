"""Generated from Smithy shape ``com.amazonaws.quicksight#SingleAxisOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.y_axis_options


class SingleAxisOptions(TypedDict, closed=True):
    y_axis_options: NotRequired["capo_quicksight.types.y_axis_options.YAxisOptions"]
    """<p>The Y axis options of a single axis configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SingleAxisOptions) -> dict:
    out: dict = {}
    if "y_axis_options" in value:
        import capo_quicksight.types.y_axis_options

        out["YAxisOptions"] = capo_quicksight.types.y_axis_options._serialize_json(
            value["y_axis_options"]
        )
    return out


def _deserialize_json(data: dict) -> SingleAxisOptions:
    out: SingleAxisOptions = {}  # type: ignore[typeddict-item]
    if data.get("YAxisOptions") is not None:
        import capo_quicksight.types.y_axis_options

        out["y_axis_options"] = capo_quicksight.types.y_axis_options._deserialize_json(
            data["YAxisOptions"]
        )
    return out
