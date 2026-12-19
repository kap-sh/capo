"""Generated from Smithy shape ``com.amazonaws.coda#ResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a resource that an error refers to.</p>"""
ResourceType: TypeAlias = Literal[
    "ACCESS_GROUP",
    "CAPABILITY",
    "CAPABILITY_GRANT",
    "CAPABILITY_GRANT_ASSOCIATION",
    "DELEGATION",
    "LINKED_ACCOUNT",
    "PACKAGE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ResourceType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ResourceType:
    return cast(ResourceType, data)
