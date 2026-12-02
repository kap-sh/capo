"""Generated from Smithy shape ``com.amazonaws.athena#S3AclOption``."""

from typing import Literal, TypeAlias, cast

S3AclOption: TypeAlias = Literal["BUCKET_OWNER_FULL_CONTROL",]


# --- restJson1 ser/de ---
def serialize_json(value: S3AclOption) -> str:
    return value


def deserialize_json(data: str) -> S3AclOption:
    return cast(S3AclOption, data)
