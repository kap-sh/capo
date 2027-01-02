"""Generated from Smithy shape ``com.amazonaws.inspector2#InspectorScoreDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cvss_score_details


class InspectorScoreDetails(TypedDict, closed=True):
    adjusted_cvss: NotRequired[
        "capo_inspector2.types.cvss_score_details.CvssScoreDetails"
    ]
    """<p>An object that contains details about the CVSS score given to a finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InspectorScoreDetails:
    out: InspectorScoreDetails = {}  # type: ignore[typeddict-item]
    if data.get("adjustedCvss") is not None:
        import capo_inspector2.types.cvss_score_details

        out["adjusted_cvss"] = (
            capo_inspector2.types.cvss_score_details._deserialize_json(
                data["adjustedCvss"]
            )
        )
    return out
