"""Generated from Smithy shape ``com.amazonaws.codepipeline#AcknowledgeThirdPartyJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.job_status


class AcknowledgeThirdPartyJobOutput(TypedDict, closed=True):
    status: NotRequired["capo_codepipeline.types.job_status.JobStatus"]
    """<p>The status information for the third party job, if any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcknowledgeThirdPartyJobOutput:
    out: AcknowledgeThirdPartyJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codepipeline.types.job_status

        out["status"] = capo_codepipeline.types.job_status._deserialize_aws_json_1_1(
            data["status"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AcknowledgeThirdPartyJobOutput:
    out: AcknowledgeThirdPartyJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_codepipeline.types.job_status

        out["status"] = capo_codepipeline.types.job_status._deserialize_cbor(
            data["status"]
        )
    return out
