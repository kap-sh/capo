"""Generated from Smithy shape ``com.amazonaws.guardduty#Anomaly``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.anomaly_profiles
    import capo_guardduty.types.anomaly_unusual


class Anomaly(TypedDict, closed=True):
    profiles: NotRequired["capo_guardduty.types.anomaly_profiles.AnomalyProfiles"]
    """<p>Information about the types of profiles.</p>"""
    unusual: NotRequired["capo_guardduty.types.anomaly_unusual.AnomalyUnusual"]
    """<p>Information about the behavior of the anomalies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Anomaly:
    out: Anomaly = {}  # type: ignore[typeddict-item]
    if data.get("profiles") is not None:
        import capo_guardduty.types.anomaly_profiles

        out["profiles"] = capo_guardduty.types.anomaly_profiles._deserialize_json(
            data["profiles"]
        )
    if data.get("unusual") is not None:
        import capo_guardduty.types.anomaly_unusual

        out["unusual"] = capo_guardduty.types.anomaly_unusual._deserialize_json(
            data["unusual"]
        )
    return out
