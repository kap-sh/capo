"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetReadinessCheckResourceStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.max_results


class GetReadinessCheckResourceStatusRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_route53_recovery_readiness.types.max_results.MaxResults"
    ]
    """<p>The number of objects that you want to return with this call.</p>"""
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    readiness_check_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>Name of a readiness check.</p>"""
    resource_identifier: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>The resource identifier, which is the Amazon Resource Name (ARN) or the identifier generated for the resource by Application Recovery Controller (for example, for a DNS target resource).</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetReadinessCheckResourceStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetReadinessCheckResourceStatusRequest:
    out: GetReadinessCheckResourceStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ReadinessCheckName") is not None:
        out["readiness_check_name"] = data["ReadinessCheckName"]
    else:
        out["readiness_check_name"] = ""
    if data.get("ResourceIdentifier") is not None:
        out["resource_identifier"] = data["ResourceIdentifier"]
    else:
        out["resource_identifier"] = ""
    return out
