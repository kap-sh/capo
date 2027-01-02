"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyGenerateFidelityReportContent``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list


class AutomatedReasoningPolicyGenerateFidelityReportContentDocumentsMember(
    TypedDict, closed=True
):
    documents: "capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list.AutomatedReasoningPolicyGenerateFidelityReportDocumentList"


AutomatedReasoningPolicyGenerateFidelityReportContent: TypeAlias = (
    AutomatedReasoningPolicyGenerateFidelityReportContentDocumentsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(
    value: AutomatedReasoningPolicyGenerateFidelityReportContent,
) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AutomatedReasoningPolicyGenerateFidelityReportContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "documents" in value:
        import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list

        return {
            "documents": capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list._serialize_json(
                value["documents"]
            )
        }
    else:
        raise SerializationError(
            "AutomatedReasoningPolicyGenerateFidelityReportContent: no variant present"
        )


def _redact_sensitive(
    value: AutomatedReasoningPolicyGenerateFidelityReportContent,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list

        out["documents"] = (
            capo_bedrock.types.automated_reasoning_policy_generate_fidelity_report_document_list._redact_sensitive(
                value["documents"]
            )
        )
    return out
