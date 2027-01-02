"""Generated from Smithy shape ``com.amazonaws.opensearch#OffPeakWindowOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.off_peak_window_options
    import capo_opensearch.types.option_status


class OffPeakWindowOptionsStatus(TypedDict, closed=True):
    options: NotRequired[
        "capo_opensearch.types.off_peak_window_options.OffPeakWindowOptions"
    ]
    """<p>The domain's off-peak window configuration.</p>"""
    status: NotRequired["capo_opensearch.types.option_status.OptionStatus"]
    """<p>The current status of off-peak window options.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OffPeakWindowOptionsStatus:
    out: OffPeakWindowOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.off_peak_window_options

        out["options"] = (
            capo_opensearch.types.off_peak_window_options._deserialize_json(
                data["Options"]
            )
        )
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    return out
