"""Generated from Smithy shape ``com.amazonaws.storagegateway#FileShareInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_share_arn
    import capo_storage_gateway.types.file_share_id
    import capo_storage_gateway.types.file_share_status
    import capo_storage_gateway.types.file_share_type
    import capo_storage_gateway.types.gateway_arn


class FileShareInfo(TypedDict, closed=True):
    file_share_type: NotRequired[
        "capo_storage_gateway.types.file_share_type.FileShareType"
    ]
    file_share_arn: NotRequired[
        "capo_storage_gateway.types.file_share_arn.FileShareARN"
    ]
    file_share_id: NotRequired["capo_storage_gateway.types.file_share_id.FileShareId"]
    file_share_status: NotRequired[
        "capo_storage_gateway.types.file_share_status.FileShareStatus"
    ]
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileShareInfo:
    out: FileShareInfo = {}  # type: ignore[typeddict-item]
    if data.get("FileShareType") is not None:
        import capo_storage_gateway.types.file_share_type

        out["file_share_type"] = (
            capo_storage_gateway.types.file_share_type._deserialize_aws_json_1_1(
                data["FileShareType"]
            )
        )
    if data.get("FileShareARN") is not None:
        out["file_share_arn"] = data["FileShareARN"]
    if data.get("FileShareId") is not None:
        out["file_share_id"] = data["FileShareId"]
    if data.get("FileShareStatus") is not None:
        out["file_share_status"] = data["FileShareStatus"]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    return out
