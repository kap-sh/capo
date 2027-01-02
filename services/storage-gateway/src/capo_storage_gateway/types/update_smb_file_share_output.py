"""Generated from Smithy shape ``com.amazonaws.storagegateway#UpdateSMBFileShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_share_arn


class UpdateSMBFileShareOutput(TypedDict, closed=True):
    file_share_arn: NotRequired[
        "capo_storage_gateway.types.file_share_arn.FileShareARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the updated SMB file share.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSMBFileShareOutput:
    out: UpdateSMBFileShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("FileShareARN") is not None:
        out["file_share_arn"] = data["FileShareARN"]
    return out
