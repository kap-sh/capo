"""Generated from Smithy shape ``com.amazonaws.ssmincidents#IncidentRecordSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.incident_record_summary

IncidentRecordSummaryList: TypeAlias = list[
    "capo_ssm_incidents.types.incident_record_summary.IncidentRecordSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IncidentRecordSummaryList:
    import capo_ssm_incidents.types.incident_record_summary

    out: IncidentRecordSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_incidents.types.incident_record_summary._deserialize_json(item)
        )
    return out
