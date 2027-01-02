"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#NLBResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class NLBResource(TypedDict, closed=True):
    arn: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The Network Load Balancer resource Amazon Resource Name (ARN).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NLBResource) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    return out


def _deserialize_json(data: dict) -> NLBResource:
    out: NLBResource = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
