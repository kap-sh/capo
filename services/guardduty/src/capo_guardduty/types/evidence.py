"""Generated from Smithy shape ``com.amazonaws.guardduty#Evidence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.threat_intelligence_details


class Evidence(TypedDict, closed=True):
    threat_intelligence_details: NotRequired[
        "capo_guardduty.types.threat_intelligence_details.ThreatIntelligenceDetails"
    ]
    """<p>A list of threat intelligence details related to the evidence.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Evidence:
    out: Evidence = {}  # type: ignore[typeddict-item]
    if data.get("threatIntelligenceDetails") is not None:
        import capo_guardduty.types.threat_intelligence_details

        out["threat_intelligence_details"] = (
            capo_guardduty.types.threat_intelligence_details._deserialize_json(
                data["threatIntelligenceDetails"]
            )
        )
    return out
