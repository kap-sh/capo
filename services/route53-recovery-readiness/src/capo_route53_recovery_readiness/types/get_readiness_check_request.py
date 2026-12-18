"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetReadinessCheckRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class GetReadinessCheckRequest(TypedDict, closed=True):
    readiness_check_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>Name of a readiness check.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetReadinessCheckRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetReadinessCheckRequest:
    out: GetReadinessCheckRequest = {}  # type: ignore[typeddict-item]
    if data.get("ReadinessCheckName") is not None:
        out["readiness_check_name"] = data["ReadinessCheckName"]
    else:
        out["readiness_check_name"] = ""
    return out
