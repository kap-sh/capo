"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeRemediationTaskDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.code_remediation_task_details

CodeRemediationTaskDetailsList: TypeAlias = list[
    "capo_securityagent.types.code_remediation_task_details.CodeRemediationTaskDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeRemediationTaskDetailsList:
    import capo_securityagent.types.code_remediation_task_details

    out: CodeRemediationTaskDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.code_remediation_task_details._deserialize_json(
                item
            )
        )
    return out
