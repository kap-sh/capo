"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetRecoveryGroupReadinessSummaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.max_results


class GetRecoveryGroupReadinessSummaryRequest(TypedDict, closed=True):
    max_results: NotRequired[
        "capo_route53_recovery_readiness.types.max_results.MaxResults"
    ]
    """<p>The number of objects that you want to return with this call.</p>"""
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    recovery_group_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>The name of a recovery group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRecoveryGroupReadinessSummaryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRecoveryGroupReadinessSummaryRequest:
    out: GetRecoveryGroupReadinessSummaryRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RecoveryGroupName") is not None:
        out["recovery_group_name"] = data["RecoveryGroupName"]
    else:
        out["recovery_group_name"] = ""
    return out
