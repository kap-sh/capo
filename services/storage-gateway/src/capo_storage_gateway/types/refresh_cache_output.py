"""Generated from Smithy shape ``com.amazonaws.storagegateway#RefreshCacheOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_share_arn
    import capo_storage_gateway.types.notification_id


class RefreshCacheOutput(TypedDict, closed=True):
    file_share_arn: NotRequired[
        "capo_storage_gateway.types.file_share_arn.FileShareARN"
    ]
    notification_id: NotRequired[
        "capo_storage_gateway.types.notification_id.NotificationId"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RefreshCacheOutput:
    out: RefreshCacheOutput = {}  # type: ignore[typeddict-item]
    if data.get("FileShareARN") is not None:
        out["file_share_arn"] = data["FileShareARN"]
    if data.get("NotificationId") is not None:
        out["notification_id"] = data["NotificationId"]
    return out
