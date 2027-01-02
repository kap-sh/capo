"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeVTLDevicesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.marker
    import capo_storage_gateway.types.vtl_devices


class DescribeVTLDevicesOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    vtl_devices: NotRequired["capo_storage_gateway.types.vtl_devices.VTLDevices"]
    """<p>An array of VTL device objects composed of the Amazon Resource Name (ARN) of the VTL devices.</p>"""
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>An opaque string that indicates the position at which the VTL devices that were fetched for description ended. Use the marker in your next request to fetch the next set of VTL devices in the list. If there are no more VTL devices to describe, this field does not appear in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeVTLDevicesOutput:
    out: DescribeVTLDevicesOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("VTLDevices") is not None:
        import capo_storage_gateway.types.vtl_devices

        out["vtl_devices"] = (
            capo_storage_gateway.types.vtl_devices._deserialize_aws_json_1_1(
                data["VTLDevices"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
