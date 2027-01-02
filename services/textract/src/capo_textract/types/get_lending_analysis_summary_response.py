"""Generated from Smithy shape ``com.amazonaws.textract#GetLendingAnalysisSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document_metadata
    import capo_textract.types.job_status
    import capo_textract.types.lending_summary
    import capo_textract.types.status_message
    import capo_textract.types.string
    import capo_textract.types.warnings


class GetLendingAnalysisSummaryResponse(TypedDict, closed=True):
    document_metadata: NotRequired[
        "capo_textract.types.document_metadata.DocumentMetadata"
    ]
    job_status: NotRequired["capo_textract.types.job_status.JobStatus"]
    """<p> The current status of the lending analysis job. </p>"""
    summary: NotRequired["capo_textract.types.lending_summary.LendingSummary"]
    """<p> Contains summary information for documents grouped by type.</p>"""
    warnings: NotRequired["capo_textract.types.warnings.Warnings"]
    """<p>A list of warnings that occurred during the lending analysis operation.</p>"""
    status_message: NotRequired["capo_textract.types.status_message.StatusMessage"]
    """<p>Returns if the lending analysis could not be completed. Contains explanation for what error occurred.</p>"""
    analyze_lending_model_version: NotRequired["capo_textract.types.string.String"]
    """<p>The current model version of the Analyze Lending API.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetLendingAnalysisSummaryResponse:
    out: GetLendingAnalysisSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_aws_json_1_1(
                data["DocumentMetadata"]
            )
        )
    if data.get("JobStatus") is not None:
        import capo_textract.types.job_status

        out["job_status"] = capo_textract.types.job_status._deserialize_aws_json_1_1(
            data["JobStatus"]
        )
    if data.get("Summary") is not None:
        import capo_textract.types.lending_summary

        out["summary"] = capo_textract.types.lending_summary._deserialize_aws_json_1_1(
            data["Summary"]
        )
    if data.get("Warnings") is not None:
        import capo_textract.types.warnings

        out["warnings"] = capo_textract.types.warnings._deserialize_aws_json_1_1(
            data["Warnings"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("AnalyzeLendingModelVersion") is not None:
        out["analyze_lending_model_version"] = data["AnalyzeLendingModelVersion"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetLendingAnalysisSummaryResponse:
    out: GetLendingAnalysisSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("DocumentMetadata") is not None:
        import capo_textract.types.document_metadata

        out["document_metadata"] = (
            capo_textract.types.document_metadata._deserialize_cbor(
                data["DocumentMetadata"]
            )
        )
    if data.get("JobStatus") is not None:
        import capo_textract.types.job_status

        out["job_status"] = capo_textract.types.job_status._deserialize_cbor(
            data["JobStatus"]
        )
    if data.get("Summary") is not None:
        import capo_textract.types.lending_summary

        out["summary"] = capo_textract.types.lending_summary._deserialize_cbor(
            data["Summary"]
        )
    if data.get("Warnings") is not None:
        import capo_textract.types.warnings

        out["warnings"] = capo_textract.types.warnings._deserialize_cbor(
            data["Warnings"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("AnalyzeLendingModelVersion") is not None:
        out["analyze_lending_model_version"] = data["AnalyzeLendingModelVersion"]
    return out
