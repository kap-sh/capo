"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetRecommendationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.code
    import capo_compute_optimizer.types.identifier
    import capo_compute_optimizer.types.message


class GetRecommendationError(TypedDict, closed=True):
    identifier: NotRequired["capo_compute_optimizer.types.identifier.Identifier"]
    """<p>The ID of the error.</p>"""
    code: NotRequired["capo_compute_optimizer.types.code.Code"]
    """<p>The error code.</p>"""
    message: NotRequired["capo_compute_optimizer.types.message.Message"]
    """<p>The message, or reason, for the error.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRecommendationError:
    out: GetRecommendationError = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetRecommendationError:
    out: GetRecommendationError = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
