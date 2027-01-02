"""Generated from Smithy shape ``com.amazonaws.connect#AudioQualityMetricsInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.audio_quality_score
    import capo_connect.types.potential_audio_quality_issues


class AudioQualityMetricsInfo(TypedDict, closed=True):
    quality_score: "capo_connect.types.audio_quality_score.AudioQualityScore"
    """<p>Number measuring the estimated quality of the media connection.</p>"""
    potential_quality_issues: NotRequired[
        "capo_connect.types.potential_audio_quality_issues.PotentialAudioQualityIssues"
    ]
    """<p>List of potential issues causing degradation of quality on a media connection. If the service did not detect any potential quality issues the list is empty.</p> <p>Valid values: <code>HighPacketLoss</code> | <code>HighRoundTripTime</code> | <code>HighJitterBuffer</code> </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AudioQualityMetricsInfo:
    out: AudioQualityMetricsInfo = {}  # type: ignore[typeddict-item]
    if data.get("QualityScore") is not None:
        out["quality_score"] = float(data["QualityScore"])
    else:
        out["quality_score"] = 0
    if data.get("PotentialQualityIssues") is not None:
        import capo_connect.types.potential_audio_quality_issues

        out["potential_quality_issues"] = (
            capo_connect.types.potential_audio_quality_issues._deserialize_json(
                data["PotentialQualityIssues"]
            )
        )
    return out
