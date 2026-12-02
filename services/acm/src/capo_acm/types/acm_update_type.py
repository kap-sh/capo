"""Generated from Smithy shape ``com.amazonaws.acm#AcmUpdateType``."""

from typing import Literal, TypeAlias, cast

"""What an AWS Certificate Manager (ACM) update changes. For what each value means, see UpdateType in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmUpdateType: TypeAlias = Literal["DOMAIN_VALIDATION_METHOD",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmUpdateType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmUpdateType:
    return cast(AcmUpdateType, data)
