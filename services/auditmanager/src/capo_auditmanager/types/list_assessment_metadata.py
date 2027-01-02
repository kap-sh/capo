"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListAssessmentMetadata``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_metadata_item

ListAssessmentMetadata: TypeAlias = list[
    "capo_auditmanager.types.assessment_metadata_item.AssessmentMetadataItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListAssessmentMetadata:
    import capo_auditmanager.types.assessment_metadata_item

    out: ListAssessmentMetadata = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.assessment_metadata_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ListAssessmentMetadata) -> list[Any]:
    import capo_auditmanager.types.assessment_metadata_item

    return [
        capo_auditmanager.types.assessment_metadata_item._redact_sensitive(item)
        for item in value
    ]
