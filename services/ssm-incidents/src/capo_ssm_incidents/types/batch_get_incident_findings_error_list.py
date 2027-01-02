"""Generated from Smithy shape ``com.amazonaws.ssmincidents#BatchGetIncidentFindingsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.batch_get_incident_findings_error

BatchGetIncidentFindingsErrorList: TypeAlias = list[
    "capo_ssm_incidents.types.batch_get_incident_findings_error.BatchGetIncidentFindingsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetIncidentFindingsErrorList:
    import capo_ssm_incidents.types.batch_get_incident_findings_error

    out: BatchGetIncidentFindingsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_incidents.types.batch_get_incident_findings_error._deserialize_json(
                item
            )
        )
    return out
