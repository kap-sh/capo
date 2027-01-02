"""Generated from Smithy shape ``com.amazonaws.quicksight#RadarChartAreaStyleSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.visibility


class RadarChartAreaStyleSettings(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility settings of a radar chart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RadarChartAreaStyleSettings) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    return out


def _deserialize_json(data: dict) -> RadarChartAreaStyleSettings:
    out: RadarChartAreaStyleSettings = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    return out
