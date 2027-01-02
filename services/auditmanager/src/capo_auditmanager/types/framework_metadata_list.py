"""Generated from Smithy shape ``com.amazonaws.auditmanager#FrameworkMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_framework_metadata

FrameworkMetadataList: TypeAlias = list[
    "capo_auditmanager.types.assessment_framework_metadata.AssessmentFrameworkMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FrameworkMetadataList:
    import capo_auditmanager.types.assessment_framework_metadata

    out: FrameworkMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.assessment_framework_metadata._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: FrameworkMetadataList) -> list[Any]:
    import capo_auditmanager.types.assessment_framework_metadata

    return [
        capo_auditmanager.types.assessment_framework_metadata._redact_sensitive(item)
        for item in value
    ]
