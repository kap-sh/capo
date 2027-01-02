"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteVPCConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.vpc_connection_availability_status
    import capo_quicksight.types.vpc_connection_resource_id_unrestricted
    import capo_quicksight.types.vpc_connection_resource_status


class DeleteVPCConnectionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the deleted VPC connection.</p>"""
    vpc_connection_id: NotRequired[
        "capo_quicksight.types.vpc_connection_resource_id_unrestricted.VPCConnectionResourceIdUnrestricted"
    ]
    """<p>The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account.</p>"""
    deletion_status: NotRequired[
        "capo_quicksight.types.vpc_connection_resource_status.VPCConnectionResourceStatus"
    ]
    """<p>The deletion status of the VPC connection.</p>"""
    availability_status: NotRequired[
        "capo_quicksight.types.vpc_connection_availability_status.VPCConnectionAvailabilityStatus"
    ]
    """<p>The availability status of the VPC connection.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVPCConnectionResponse:
    out: DeleteVPCConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("VPCConnectionId") is not None:
        out["vpc_connection_id"] = data["VPCConnectionId"]
    if data.get("DeletionStatus") is not None:
        import capo_quicksight.types.vpc_connection_resource_status

        out["deletion_status"] = (
            capo_quicksight.types.vpc_connection_resource_status._deserialize_json(
                data["DeletionStatus"]
            )
        )
    if data.get("AvailabilityStatus") is not None:
        import capo_quicksight.types.vpc_connection_availability_status

        out["availability_status"] = (
            capo_quicksight.types.vpc_connection_availability_status._deserialize_json(
                data["AvailabilityStatus"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
