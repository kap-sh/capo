"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyWorkflowTypeContent``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content
    import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content
    import capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content


class AutomatedReasoningPolicyWorkflowTypeContentDocumentsMember(
    TypedDict, closed=True
):
    documents: "capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list.AutomatedReasoningPolicyBuildWorkflowDocumentList"


class AutomatedReasoningPolicyWorkflowTypeContentPolicyRepairAssetsMember(
    TypedDict, closed=True
):
    policyRepairAssets: "capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content.AutomatedReasoningPolicyBuildWorkflowRepairContent"


class AutomatedReasoningPolicyWorkflowTypeContentGenerateFidelityReportContentMember(
    TypedDict, closed=True
):
    generateFidelityReportContent: "capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content.AutomatedReasoningPolicyGenerateFidelityReportContent"


class AutomatedReasoningPolicyWorkflowTypeContentIterativeRefinementContentMember(
    TypedDict, closed=True
):
    iterativeRefinementContent: "capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content.AutomatedReasoningPolicyIterativeRefinementContent"


AutomatedReasoningPolicyWorkflowTypeContent: TypeAlias = (
    AutomatedReasoningPolicyWorkflowTypeContentDocumentsMember
    | AutomatedReasoningPolicyWorkflowTypeContentPolicyRepairAssetsMember
    | AutomatedReasoningPolicyWorkflowTypeContentGenerateFidelityReportContentMember
    | AutomatedReasoningPolicyWorkflowTypeContentIterativeRefinementContentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AutomatedReasoningPolicyWorkflowTypeContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AutomatedReasoningPolicyWorkflowTypeContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "documents" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list

        return {
            "documents": capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list._serialize_json(
                value["documents"]
            )
        }
    elif "policyRepairAssets" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content

        return {
            "policyRepairAssets": capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content._serialize_json(
                value["policyRepairAssets"]
            )
        }
    elif "generateFidelityReportContent" in value:
        import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content

        return {
            "generateFidelityReportContent": capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content._serialize_json(
                value["generateFidelityReportContent"]
            )
        }
    elif "iterativeRefinementContent" in value:
        import capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content

        return {
            "iterativeRefinementContent": capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content._serialize_json(
                value["iterativeRefinementContent"]
            )
        }
    else:
        raise SerializationError(
            "AutomatedReasoningPolicyWorkflowTypeContent: no variant present"
        )


def _redact_sensitive(
    value: AutomatedReasoningPolicyWorkflowTypeContent,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list

        out["documents"] = (
            capo_bedrock.types.automated_reasoning_policy_build_workflow_document_list._redact_sensitive(
                value["documents"]
            )
        )
    if "policyRepairAssets" in value:
        import capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content

        out["policyRepairAssets"] = (
            capo_bedrock.types.automated_reasoning_policy_build_workflow_repair_content._redact_sensitive(
                value["policyRepairAssets"]
            )
        )
    if "generateFidelityReportContent" in value:
        import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content

        out["generateFidelityReportContent"] = (
            capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_content._redact_sensitive(
                value["generateFidelityReportContent"]
            )
        )
    if "iterativeRefinementContent" in value:
        import capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content

        out["iterativeRefinementContent"] = (
            capo_bedrock.types.automated_reasoning_policy_iterative_refinement_content._redact_sensitive(
                value["iterativeRefinementContent"]
            )
        )
    return out
