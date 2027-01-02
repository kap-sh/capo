"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListLocalDisksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.disks
    import capo_storage_gateway.types.gateway_arn


class ListLocalDisksOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    disks: NotRequired["capo_storage_gateway.types.disks.Disks"]
    """<p>A JSON object containing the following fields:</p> <ul> <li> <p> <a>ListLocalDisksOutput$Disks</a> </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLocalDisksOutput:
    out: ListLocalDisksOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("Disks") is not None:
        import capo_storage_gateway.types.disks

        out["disks"] = capo_storage_gateway.types.disks._deserialize_aws_json_1_1(
            data["Disks"]
        )
    return out
