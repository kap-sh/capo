"""Generated from Smithy shape ``com.amazonaws.lightsail#UpdateSubdomainAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.operation
    import capo_lightsail.types.subdomain


class UpdateSubdomainAssociationResult(TypedDict, closed=True):
    subdomain: NotRequired["capo_lightsail.types.subdomain.Subdomain"]
    """<p>An object that describes the subdomain that was updated.</p>"""
    operation: NotRequired["capo_lightsail.types.operation.Operation"]
    """<p>An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSubdomainAssociationResult:
    out: UpdateSubdomainAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("subdomain") is not None:
        import capo_lightsail.types.subdomain

        out["subdomain"] = capo_lightsail.types.subdomain._deserialize_aws_json_1_1(
            data["subdomain"]
        )
    if data.get("operation") is not None:
        import capo_lightsail.types.operation

        out["operation"] = capo_lightsail.types.operation._deserialize_aws_json_1_1(
            data["operation"]
        )
    return out
