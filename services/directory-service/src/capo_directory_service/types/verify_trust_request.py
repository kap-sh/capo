"""Generated from Smithy shape ``com.amazonaws.directoryservice#VerifyTrustRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.trust_id


class VerifyTrustRequest(TypedDict, closed=True):
    trust_id: "capo_directory_service.types.trust_id.TrustId"
    """<p>The unique Trust ID of the trust relationship to verify.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VerifyTrustRequest) -> dict:
    out: dict = {}
    out["TrustId"] = value["trust_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VerifyTrustRequest) -> dict:
    out: dict = {}
    out["TrustId"] = value["trust_id"]
    return out
