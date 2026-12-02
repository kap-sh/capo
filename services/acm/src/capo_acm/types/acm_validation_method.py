"""Generated from Smithy shape ``com.amazonaws.acm#AcmValidationMethod``."""

from typing import Literal, TypeAlias, cast

"""How AWS Certificate Manager (ACM) validates domain ownership. For what each value means, see ValidationMethod in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmValidationMethod: TypeAlias = Literal[
    "EMAIL",
    "DNS",
    "HTTP",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmValidationMethod) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmValidationMethod:
    return cast(AcmValidationMethod, data)
