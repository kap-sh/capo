"""Generated from Smithy shape ``com.amazonaws.voiceid#DescribeFraudsterRegistrationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.domain_id
    import capo_voice_id.types.job_id


class DescribeFraudsterRegistrationJobRequest(TypedDict, closed=True):
    domain_id: "capo_voice_id.types.domain_id.DomainId"
    """<p>The identifier of the domain that contains the fraudster registration job.</p>"""
    job_id: "capo_voice_id.types.job_id.JobId"
    """<p>The identifier of the fraudster registration job you are describing.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeFraudsterRegistrationJobRequest) -> dict:
    out: dict = {}
    out["DomainId"] = value["domain_id"]
    out["JobId"] = value["job_id"]
    return out
