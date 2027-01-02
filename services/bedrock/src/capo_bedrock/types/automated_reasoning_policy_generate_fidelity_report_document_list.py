"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyGenerateFidelityReportDocumentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_document

AutomatedReasoningPolicyGenerateFidelityReportDocumentList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_build_workflow_document.AutomatedReasoningPolicyBuildWorkflowDocument"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AutomatedReasoningPolicyGenerateFidelityReportDocumentList,
) -> list:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_document

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.automated_reasoning_policy_build_workflow_document._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: AutomatedReasoningPolicyGenerateFidelityReportDocumentList,
) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_document

    return [
        capo_bedrock.types.automated_reasoning_policy_build_workflow_document._redact_sensitive(
            item
        )
        for item in value
    ]
