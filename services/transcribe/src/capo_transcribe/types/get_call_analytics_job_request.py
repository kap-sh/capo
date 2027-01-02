"""Generated from Smithy shape ``com.amazonaws.transcribe#GetCallAnalyticsJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.call_analytics_job_name


class GetCallAnalyticsJobRequest(TypedDict, closed=True):
    call_analytics_job_name: (
        "capo_transcribe.types.call_analytics_job_name.CallAnalyticsJobName"
    )
    """<p>The name of the Call Analytics job you want information about. Job names are case sensitive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetCallAnalyticsJobRequest) -> dict:
    out: dict = {}
    out["CallAnalyticsJobName"] = value["call_analytics_job_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetCallAnalyticsJobRequest) -> dict:
    out: dict = {}
    out["CallAnalyticsJobName"] = value["call_analytics_job_name"]
    return out
