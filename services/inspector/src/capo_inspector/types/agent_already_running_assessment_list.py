"""Generated from Smithy shape ``com.amazonaws.inspector#AgentAlreadyRunningAssessmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.agent_already_running_assessment

AgentAlreadyRunningAssessmentList: TypeAlias = list[
    "capo_inspector.types.agent_already_running_assessment.AgentAlreadyRunningAssessment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentAlreadyRunningAssessmentList:
    import capo_inspector.types.agent_already_running_assessment

    out: AgentAlreadyRunningAssessmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.agent_already_running_assessment._deserialize_aws_json_1_1(
                item
            )
        )
    return out
