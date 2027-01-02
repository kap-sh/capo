"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetAutoMergingPreviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.conflict_resolution
    import capo_customer_profiles.types.consolidation
    import capo_customer_profiles.types.double0_to1
    import capo_customer_profiles.types.name


class GetAutoMergingPreviewRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    consolidation: "capo_customer_profiles.types.consolidation.Consolidation"
    """<p>A list of matching attributes that represent matching criteria.</p>"""
    conflict_resolution: (
        "capo_customer_profiles.types.conflict_resolution.ConflictResolution"
    )
    """<p>How the auto-merging process should resolve conflicts between different profiles.</p>"""
    min_allowed_confidence_score_for_merging: NotRequired[
        "capo_customer_profiles.types.double0_to1.Double0To1"
    ]
    """<p>Minimum confidence score required for profiles within a matching group to be merged during the auto-merge process.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAutoMergingPreviewRequest) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.consolidation

    out["Consolidation"] = capo_customer_profiles.types.consolidation._serialize_json(
        value["consolidation"]
    )
    import capo_customer_profiles.types.conflict_resolution

    out["ConflictResolution"] = (
        capo_customer_profiles.types.conflict_resolution._serialize_json(
            value["conflict_resolution"]
        )
    )
    if "min_allowed_confidence_score_for_merging" in value:
        out["MinAllowedConfidenceScoreForMerging"] = (
            "NaN"
            if value["min_allowed_confidence_score_for_merging"]
            != value["min_allowed_confidence_score_for_merging"]
            else "Infinity"
            if value["min_allowed_confidence_score_for_merging"] == float("inf")
            else "-Infinity"
            if value["min_allowed_confidence_score_for_merging"] == float("-inf")
            else value["min_allowed_confidence_score_for_merging"]
        )
    return out
