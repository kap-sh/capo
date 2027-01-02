"""Generated from Smithy shape ``com.amazonaws.storagegateway#AddWorkingStorageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_ids
    import capo_storage_gateway.types.gateway_arn


class AddWorkingStorageInput(TypedDict, closed=True):
    gateway_arn: "capo_storage_gateway.types.gateway_arn.GatewayARN"
    disk_ids: "capo_storage_gateway.types.disk_ids.DiskIds"
    """<p>An array of strings that identify disks that are to be configured as working storage. Each string has a minimum length of 1 and maximum length of 300. You can get the disk IDs from the <a>ListLocalDisks</a> API.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddWorkingStorageInput) -> dict:
    out: dict = {}
    out["GatewayARN"] = value["gateway_arn"]
    import capo_storage_gateway.types.disk_ids

    out["DiskIds"] = capo_storage_gateway.types.disk_ids._serialize_aws_json_1_1(
        value["disk_ids"]
    )
    return out
