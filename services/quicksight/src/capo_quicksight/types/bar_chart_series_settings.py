"""Generated from Smithy shape ``com.amazonaws.quicksight#BarChartSeriesSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.border_settings
    import capo_quicksight.types.decal_settings


class BarChartSeriesSettings(TypedDict, closed=True):
    decal_settings: NotRequired["capo_quicksight.types.decal_settings.DecalSettings"]
    """<p>Decal settings for the bar series.</p>"""
    border_settings: NotRequired["capo_quicksight.types.border_settings.BorderSettings"]
    """<p>Border settings for the bar series.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BarChartSeriesSettings) -> dict:
    out: dict = {}
    if "decal_settings" in value:
        import capo_quicksight.types.decal_settings

        out["DecalSettings"] = capo_quicksight.types.decal_settings._serialize_json(
            value["decal_settings"]
        )
    if "border_settings" in value:
        import capo_quicksight.types.border_settings

        out["BorderSettings"] = capo_quicksight.types.border_settings._serialize_json(
            value["border_settings"]
        )
    return out


def _deserialize_json(data: dict) -> BarChartSeriesSettings:
    out: BarChartSeriesSettings = {}  # type: ignore[typeddict-item]
    if data.get("DecalSettings") is not None:
        import capo_quicksight.types.decal_settings

        out["decal_settings"] = capo_quicksight.types.decal_settings._deserialize_json(
            data["DecalSettings"]
        )
    if data.get("BorderSettings") is not None:
        import capo_quicksight.types.border_settings

        out["border_settings"] = (
            capo_quicksight.types.border_settings._deserialize_json(
                data["BorderSettings"]
            )
        )
    return out
