"""Generated from Smithy shape ``com.amazonaws.coda#GrantType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a capability grant.</p>"""
GrantType: TypeAlias = Literal[
    "DELEGATION_AND_ACCESS",
    "DELEGATION_ONLY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GrantType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> GrantType:
    return cast(GrantType, data)
