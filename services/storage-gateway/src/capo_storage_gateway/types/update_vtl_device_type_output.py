"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateVTLDeviceTypeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.vtl_device_arn


class UpdateVTLDeviceTypeOutput(TypedDict, closed=True):
    vtl_device_arn: NotRequired[
        "capo_storage_gateway.types.vtl_device_arn.VTLDeviceARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the medium changer you have selected.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateVTLDeviceTypeOutput:
    out: UpdateVTLDeviceTypeOutput = {}  # type: ignore[typeddict-item]
    if data.get("VTLDeviceARN") is not None:
        out["vtl_device_arn"] = data["VTLDeviceARN"]
    return out
