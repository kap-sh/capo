"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#DeleteResourceSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class DeleteResourceSetRequest(TypedDict, closed=True):
    resource_set_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>Name of a resource set.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResourceSetRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResourceSetRequest:
    out: DeleteResourceSetRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceSetName") is not None:
        out["resource_set_name"] = data["ResourceSetName"]
    else:
        out["resource_set_name"] = ""
    return out
