"""Generated from Smithy shape ``com.amazonaws.datazone#S3Permissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.s3_permission

S3Permissions: TypeAlias = list["capo_datazone.types.s3_permission.S3Permission"]


# --- restJson1 ser/de ---
def _serialize_json(value: S3Permissions) -> list:
    import capo_datazone.types.s3_permission

    out: list = []
    for item in value:
        out.append(capo_datazone.types.s3_permission._serialize_json(item))
    return out


def _deserialize_json(data: list) -> S3Permissions:
    import capo_datazone.types.s3_permission

    out: S3Permissions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.s3_permission._deserialize_json(item))
    return out
