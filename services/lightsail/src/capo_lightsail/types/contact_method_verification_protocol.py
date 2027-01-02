"""Generated from Smithy shape ``com.amazonaws.lightsail#ContactMethodVerificationProtocol``."""

from typing import Literal, TypeAlias

ContactMethodVerificationProtocol: TypeAlias = Literal["Email",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContactMethodVerificationProtocol) -> str:
    return value
