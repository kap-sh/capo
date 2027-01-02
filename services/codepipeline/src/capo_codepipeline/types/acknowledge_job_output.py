"""Generated from Smithy shape ``com.amazonaws.codepipeline#AcknowledgeJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.job_status


class AcknowledgeJobOutput(TypedDict, closed=True):
    status: NotRequired["capo_codepipeline.types.job_status.JobStatus"]
    """<p>Whether the job worker has received the specified job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcknowledgeJobOutput:
    out: AcknowledgeJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codepipeline.types.job_status

        out["status"] = capo_codepipeline.types.job_status._deserialize_aws_json_1_1(
            data["status"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AcknowledgeJobOutput:
    out: AcknowledgeJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codepipeline.types.job_status

        out["status"] = capo_codepipeline.types.job_status._deserialize_cbor(
            data["status"]
        )
    return out
