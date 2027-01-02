"""Generated from Smithy shape ``com.amazonaws.auditmanager#ControlInsightsMetadataByAssessment``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.control_insights_metadata_by_assessment_item

ControlInsightsMetadataByAssessment: TypeAlias = list[
    "capo_auditmanager.types.control_insights_metadata_by_assessment_item.ControlInsightsMetadataByAssessmentItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlInsightsMetadataByAssessment:
    import capo_auditmanager.types.control_insights_metadata_by_assessment_item

    out: ControlInsightsMetadataByAssessment = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.control_insights_metadata_by_assessment_item._deserialize_json(
                item
            )
        )
    return out
