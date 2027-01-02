"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentFrameworkShareRequestList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_framework_share_request

AssessmentFrameworkShareRequestList: TypeAlias = list[
    "capo_auditmanager.types.assessment_framework_share_request.AssessmentFrameworkShareRequest"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssessmentFrameworkShareRequestList:
    import capo_auditmanager.types.assessment_framework_share_request

    out: AssessmentFrameworkShareRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.assessment_framework_share_request._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AssessmentFrameworkShareRequestList) -> list[Any]:
    import capo_auditmanager.types.assessment_framework_share_request

    return [
        capo_auditmanager.types.assessment_framework_share_request._redact_sensitive(
            item
        )
        for item in value
    ]
