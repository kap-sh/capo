"""Generated from Smithy shape ``com.amazonaws.fsx#FileCacheType``."""

from typing import Literal, TypeAlias, cast

FileCacheType: TypeAlias = Literal["LUSTRE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FileCacheType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> FileCacheType:
    return cast(FileCacheType, data)
