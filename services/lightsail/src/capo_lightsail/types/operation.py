"""Generated from Smithy shape ``com.amazonaws.lightsail#Operation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.boolean
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.operation_status
    import capo_lightsail.types.operation_type
    import capo_lightsail.types.resource_location
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type
    import capo_lightsail.types.string


class Operation(TypedDict, closed=True):
    id: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the operation.</p>"""
    resource_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The resource name.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The resource type. </p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the operation was initialized (<code>1479816991.349</code>).</p>"""
    location: NotRequired["capo_lightsail.types.resource_location.ResourceLocation"]
    """<p>The Amazon Web Services Region and Availability Zone.</p>"""
    is_terminal: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value indicating whether the operation is terminal.</p>"""
    operation_details: NotRequired["capo_lightsail.types.string.string"]
    """<p>Details about the operation (<code>Debian-1GB-Ohio-1</code>).</p>"""
    operation_type: NotRequired["capo_lightsail.types.operation_type.OperationType"]
    """<p>The type of operation. </p>"""
    status: NotRequired["capo_lightsail.types.operation_status.OperationStatus"]
    """<p>The status of the operation. </p>"""
    status_changed_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the status was changed (<code>1479816991.349</code>).</p>"""
    error_code: NotRequired["capo_lightsail.types.string.string"]
    """<p>The error code.</p>"""
    error_details: NotRequired["capo_lightsail.types.string.string"]
    """<p>The error details.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Operation:
    out: Operation = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("location") is not None:
        import capo_lightsail.types.resource_location

        out["location"] = (
            capo_lightsail.types.resource_location._deserialize_aws_json_1_1(
                data["location"]
            )
        )
    if data.get("isTerminal") is not None:
        out["is_terminal"] = data["isTerminal"]
    if data.get("operationDetails") is not None:
        out["operation_details"] = data["operationDetails"]
    if data.get("operationType") is not None:
        import capo_lightsail.types.operation_type

        out["operation_type"] = (
            capo_lightsail.types.operation_type._deserialize_aws_json_1_1(
                data["operationType"]
            )
        )
    if data.get("status") is not None:
        import capo_lightsail.types.operation_status

        out["status"] = capo_lightsail.types.operation_status._deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("statusChangedAt") is not None:
        import capo_lightsail.types.iso_date

        out["status_changed_at"] = (
            capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
                data["statusChangedAt"]
            )
        )
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorDetails") is not None:
        out["error_details"] = data["errorDetails"]
    return out
