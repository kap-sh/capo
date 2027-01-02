"""Generated from Smithy shape ``com.amazonaws.directoryservice#VerifyTrustResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.trust_id


class VerifyTrustResult(TypedDict, closed=True):
    trust_id: NotRequired["capo_directory_service.types.trust_id.TrustId"]
    """<p>The unique Trust ID of the trust relationship that was verified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VerifyTrustResult:
    out: VerifyTrustResult = {}  # type: ignore[typeddict-item]
    if data.get("TrustId") is not None:
        out["trust_id"] = data["TrustId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> VerifyTrustResult:
    out: VerifyTrustResult = {}  # type: ignore[typeddict-item]
    if data.get("TrustId") is not None:
        out["trust_id"] = data["TrustId"]
    return out
