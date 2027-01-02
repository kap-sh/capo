"""Generated from Smithy shape ``com.amazonaws.acm#MaterialType``."""

from typing import Literal, TypeAlias, cast

"""The kind of certificate material. Values can be added; clients must accept values they do not know."""
MaterialType: TypeAlias = Literal["X509_CERTIFICATE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MaterialType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> MaterialType:
    return cast(MaterialType, data)
