"""Generated from Smithy shape ``com.amazonaws.textract#GetDocumentInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.error_message
    import capo_textract.types.error_type
    import capo_textract.types.job_status
    import capo_textract.types.output_configuration


class GetDocumentInsightsResponse(TypedDict, closed=True):
    status: "capo_textract.types.job_status.JobStatus"
    """<p>The current status of the document insights job, indicating whether it is still running, has completed, or has failed. When the job has failed, inspect <code>ErrorType</code> and <code>ErrorMessage</code> for details.</p>"""
    output_configuration: NotRequired[
        "capo_textract.types.output_configuration.OutputConfiguration"
    ]
    """<p>The Amazon S3 location where the analysis results are written.</p>"""
    error_type: NotRequired["capo_textract.types.error_type.ErrorType"]
    """<p>The type of error that caused the job to fail. Present only when the job status is a failure state.</p>"""
    error_message: NotRequired["capo_textract.types.error_message.ErrorMessage"]
    """<p>A human-readable description of the error that caused the job to fail. Present only when the job status is a failure state.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDocumentInsightsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.job_status

    out["Status"] = capo_textract.types.job_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "output_configuration" in value:
        import capo_textract.types.output_configuration

        out["OutputConfiguration"] = (
            capo_textract.types.output_configuration.serialize_aws_json_1_1(
                value["output_configuration"]
            )
        )
    if "error_type" in value:
        out["ErrorType"] = value["error_type"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDocumentInsightsResponse:
    out: GetDocumentInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_textract.types.job_status

        out["status"] = capo_textract.types.job_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_textract.types.job_status.JobStatus", "")
    if data.get("OutputConfiguration") is not None:
        import capo_textract.types.output_configuration

        out["output_configuration"] = (
            capo_textract.types.output_configuration.deserialize_aws_json_1_1(
                data["OutputConfiguration"]
            )
        )
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetDocumentInsightsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.job_status

    out["Status"] = capo_textract.types.job_status.serialize_cbor(value["status"])
    if "output_configuration" in value:
        import capo_textract.types.output_configuration

        out["OutputConfiguration"] = (
            capo_textract.types.output_configuration.serialize_cbor(
                value["output_configuration"]
            )
        )
    if "error_type" in value:
        out["ErrorType"] = value["error_type"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_cbor(data: dict) -> GetDocumentInsightsResponse:
    out: GetDocumentInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_textract.types.job_status

        out["status"] = capo_textract.types.job_status.deserialize_cbor(data["Status"])
    else:
        import typing

        out["status"] = typing.cast("capo_textract.types.job_status.JobStatus", "")
    if data.get("OutputConfiguration") is not None:
        import capo_textract.types.output_configuration

        out["output_configuration"] = (
            capo_textract.types.output_configuration.deserialize_cbor(
                data["OutputConfiguration"]
            )
        )
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
