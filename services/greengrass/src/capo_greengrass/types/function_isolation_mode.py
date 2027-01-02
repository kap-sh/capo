"""Generated from Smithy shape ``com.amazonaws.greengrass#FunctionIsolationMode``."""

from typing import Literal, TypeAlias, cast

"""Specifies whether the Lambda function runs in a Greengrass container (default) or without containerization. Unless your scenario requires that you run without containerization, we recommend that you run in a Greengrass container. Omit this value to run the Lambda function with the default containerization for the group."""
FunctionIsolationMode: TypeAlias = Literal[
    "GreengrassContainer",
    "NoContainer",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionIsolationMode) -> str:
    return value


def _deserialize_json(data: str) -> FunctionIsolationMode:
    return cast(FunctionIsolationMode, data)
