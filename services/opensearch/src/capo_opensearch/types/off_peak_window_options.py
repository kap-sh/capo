"""Generated from Smithy shape ``com.amazonaws.opensearch#OffPeakWindowOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.off_peak_window


class OffPeakWindowOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether to enable an off-peak window.</p> <p>This option is only available when modifying a domain created prior to February 16, 2023, not when creating a new domain. All domains created after this date have the off-peak window enabled by default. You can't disable the off-peak window after it's enabled for a domain.</p>"""
    off_peak_window: NotRequired["capo_opensearch.types.off_peak_window.OffPeakWindow"]
    """<p>Off-peak window settings for the domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OffPeakWindowOptions) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "off_peak_window" in value:
        import capo_opensearch.types.off_peak_window

        out["OffPeakWindow"] = capo_opensearch.types.off_peak_window._serialize_json(
            value["off_peak_window"]
        )
    return out


def _deserialize_json(data: dict) -> OffPeakWindowOptions:
    out: OffPeakWindowOptions = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("OffPeakWindow") is not None:
        import capo_opensearch.types.off_peak_window

        out["off_peak_window"] = (
            capo_opensearch.types.off_peak_window._deserialize_json(
                data["OffPeakWindow"]
            )
        )
    return out
