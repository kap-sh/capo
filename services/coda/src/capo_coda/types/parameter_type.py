"""Generated from Smithy shape ``com.amazonaws.coda#ParameterType``."""

from typing import Literal, TypeAlias, cast

"""<p>The data type of a capability parameter value.</p>"""
ParameterType: TypeAlias = Literal[
    "STRING",
    "NUMBER",
    "BOOLEAN",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParameterType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ParameterType:
    return cast(ParameterType, data)
