"""Generated from Smithy shape ``com.amazonaws.securityhub#LoadBalancerState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class LoadBalancerState(TypedDict, closed=True):
    code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The state code. The initial state of the load balancer is provisioning.</p> <p>After the load balancer is fully set up and ready to route traffic, its state is active.</p> <p>If the load balancer could not be set up, its state is failed. </p>"""
    reason: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A description of the state.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoadBalancerState) -> dict:
    out: dict = {}
    if "code" in value:
        out["Code"] = value["code"]
    if "reason" in value:
        out["Reason"] = value["reason"]
    return out


def _deserialize_json(data: dict) -> LoadBalancerState:
    out: LoadBalancerState = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    return out
