"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRunAgentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.assessment_run_agent

AssessmentRunAgentList: TypeAlias = list[
    "capo_inspector.types.assessment_run_agent.AssessmentRunAgent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentRunAgentList:
    import capo_inspector.types.assessment_run_agent

    out: AssessmentRunAgentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.assessment_run_agent._deserialize_aws_json_1_1(item)
        )
    return out
