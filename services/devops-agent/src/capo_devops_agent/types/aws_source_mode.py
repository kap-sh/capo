"""Generated from Smithy shape ``com.amazonaws.devopsagent#AwsSourceMode``."""

from typing import Literal, TypeAlias, cast

AwsSourceMode: TypeAlias = Literal[
    "standalone",
    "organization",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsSourceMode) -> str:
    return value


def _deserialize_json(data: str) -> AwsSourceMode:
    return cast(AwsSourceMode, data)
