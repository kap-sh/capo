"""Generated from Smithy shape ``com.amazonaws.quicksight#VisibleRangeOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.percent_visible_range


class VisibleRangeOptions(TypedDict, closed=True):
    percent_range: NotRequired[
        "capo_quicksight.types.percent_visible_range.PercentVisibleRange"
    ]
    """<p>The percent range in the visible range.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VisibleRangeOptions) -> dict:
    out: dict = {}
    if "percent_range" in value:
        import capo_quicksight.types.percent_visible_range

        out["PercentRange"] = (
            capo_quicksight.types.percent_visible_range._serialize_json(
                value["percent_range"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VisibleRangeOptions:
    out: VisibleRangeOptions = {}  # type: ignore[typeddict-item]
    if data.get("PercentRange") is not None:
        import capo_quicksight.types.percent_visible_range

        out["percent_range"] = (
            capo_quicksight.types.percent_visible_range._deserialize_json(
                data["PercentRange"]
            )
        )
    return out
