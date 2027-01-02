"""Generated from Smithy shape ``com.amazonaws.support#CompletedUploadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.completed_upload

CompletedUploadList: TypeAlias = list[
    "capo_support.types.completed_upload.CompletedUpload"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompletedUploadList) -> list:
    import capo_support.types.completed_upload

    out: list = []
    for item in value:
        out.append(capo_support.types.completed_upload._serialize_aws_json_1_1(item))
    return out
