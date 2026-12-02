"""Generated from Smithy shape ``com.amazonaws.acm#AcmMetadataValidationMethod``."""

from typing import Literal, TypeAlias, cast

"""How AWS Certificate Manager (ACM) validates domain ownership. For what each value means, see ValidationMethod in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmMetadataValidationMethod: TypeAlias = Literal[
    "EMAIL",
    "DNS",
    "HTTP",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmMetadataValidationMethod) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmMetadataValidationMethod:
    return cast(AcmMetadataValidationMethod, data)
