"""Generated from Smithy shape ``com.amazonaws.transcribe#StartCallAnalyticsJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.call_analytics_job


class StartCallAnalyticsJobResponse(TypedDict, closed=True):
    call_analytics_job: NotRequired[
        "capo_transcribe.types.call_analytics_job.CallAnalyticsJob"
    ]
    """<p>Provides detailed information about the current Call Analytics job, including job status and, if applicable, failure reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartCallAnalyticsJobResponse:
    out: StartCallAnalyticsJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("CallAnalyticsJob") is not None:
        import capo_transcribe.types.call_analytics_job

        out["call_analytics_job"] = (
            capo_transcribe.types.call_analytics_job._deserialize_aws_json_1_1(
                data["CallAnalyticsJob"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StartCallAnalyticsJobResponse:
    out: StartCallAnalyticsJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("CallAnalyticsJob") is not None:
        import capo_transcribe.types.call_analytics_job

        out["call_analytics_job"] = (
            capo_transcribe.types.call_analytics_job._deserialize_cbor(
                data["CallAnalyticsJob"]
            )
        )
    return out
