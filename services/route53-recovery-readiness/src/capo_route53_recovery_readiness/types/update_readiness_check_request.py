"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#UpdateReadinessCheckRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class UpdateReadinessCheckRequest(TypedDict, closed=True):
    readiness_check_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>Name of a readiness check.</p>"""
    resource_set_name: NotRequired[
        "capo_route53_recovery_readiness.types.__string.__string"
    ]
    """<p>The name of the resource set to be checked.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateReadinessCheckRequest) -> dict:
    out: dict = {}
    if "resource_set_name" in value:
        out["resourceSetName"] = value["resource_set_name"]
    return out
