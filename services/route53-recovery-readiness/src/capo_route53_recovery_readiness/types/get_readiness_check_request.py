"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetReadinessCheckRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class GetReadinessCheckRequest(TypedDict, closed=True):
    readiness_check_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>Name of a readiness check.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReadinessCheckRequest) -> dict:
    out: dict = {}
    return out
