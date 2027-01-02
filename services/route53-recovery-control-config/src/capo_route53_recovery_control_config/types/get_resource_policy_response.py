"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__policy


class GetResourcePolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_route53_recovery_control_config.types.__policy.__policy"]
    """<p>The resource policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
