"""Generated from Smithy shape ``com.amazonaws.connect#CustomerQualityMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.audio_quality_metrics_info


class CustomerQualityMetrics(TypedDict, closed=True):
    audio: NotRequired[
        "capo_connect.types.audio_quality_metrics_info.AudioQualityMetricsInfo"
    ]
    """<p>Information about the audio quality of the Customer</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomerQualityMetrics:
    out: CustomerQualityMetrics = {}  # type: ignore[typeddict-item]
    if data.get("Audio") is not None:
        import capo_connect.types.audio_quality_metrics_info

        out["audio"] = capo_connect.types.audio_quality_metrics_info._deserialize_json(
            data["Audio"]
        )
    return out
