"""Generated from Smithy shape ``com.amazonaws.codepipeline#AcknowledgeThirdPartyJobInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.client_token
    import capo_codepipeline.types.nonce
    import capo_codepipeline.types.third_party_job_id


class AcknowledgeThirdPartyJobInput(TypedDict, closed=True):
    job_id: "capo_codepipeline.types.third_party_job_id.ThirdPartyJobId"
    """<p>The unique system-generated ID of the job.</p>"""
    nonce: "capo_codepipeline.types.nonce.Nonce"
    """<p>A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job worker. Get this number from the response to a <a>GetThirdPartyJobDetails</a> request.</p>"""
    client_token: "capo_codepipeline.types.client_token.ClientToken"
    """<p>The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed access to the job and its details.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcknowledgeThirdPartyJobInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    out["nonce"] = value["nonce"]
    out["clientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcknowledgeThirdPartyJobInput) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    out["nonce"] = value["nonce"]
    out["clientToken"] = value["client_token"]
    return out
