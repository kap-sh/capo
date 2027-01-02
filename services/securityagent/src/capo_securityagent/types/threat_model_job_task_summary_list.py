"""Generated from Smithy shape ``com.amazonaws.securityagent#ThreatModelJobTaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.threat_model_job_task_summary

ThreatModelJobTaskSummaryList: TypeAlias = list[
    "capo_securityagent.types.threat_model_job_task_summary.ThreatModelJobTaskSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThreatModelJobTaskSummaryList:
    import capo_securityagent.types.threat_model_job_task_summary

    out: ThreatModelJobTaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.threat_model_job_task_summary._deserialize_json(
                item
            )
        )
    return out
