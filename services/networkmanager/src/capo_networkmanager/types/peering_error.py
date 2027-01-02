"""Generated from Smithy shape ``com.amazonaws.networkmanager#PeeringError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.peering_error_code
    import capo_networkmanager.types.permissions_error_context
    import capo_networkmanager.types.resource_arn
    import capo_networkmanager.types.server_side_string


class PeeringError(TypedDict, closed=True):
    code: NotRequired["capo_networkmanager.types.peering_error_code.PeeringErrorCode"]
    """<p>The error code for the peering request.</p>"""
    message: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The message associated with the error <code>code</code>.</p>"""
    resource_arn: NotRequired["capo_networkmanager.types.resource_arn.ResourceArn"]
    """<p>The ARN of the requested peering resource.</p>"""
    request_id: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The ID of the Peering request.</p>"""
    missing_permissions_context: NotRequired[
        "capo_networkmanager.types.permissions_error_context.PermissionsErrorContext"
    ]
    """<p>Provides additional information about missing permissions for the peering error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PeeringError:
    out: PeeringError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.peering_error_code

        out["code"] = capo_networkmanager.types.peering_error_code._deserialize_json(
            data["Code"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("MissingPermissionsContext") is not None:
        import capo_networkmanager.types.permissions_error_context

        out["missing_permissions_context"] = (
            capo_networkmanager.types.permissions_error_context._deserialize_json(
                data["MissingPermissionsContext"]
            )
        )
    return out
