"""Generated from Smithy shape ``com.amazonaws.coda#OwnerType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of owner of a capability or package. A package is always owned by a service provider.</p>"""
OwnerType: TypeAlias = Literal[
    "SERVICE_PROVIDER",
    "AWS_MANAGED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OwnerType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> OwnerType:
    return cast(OwnerType, data)
