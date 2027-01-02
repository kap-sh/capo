"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#TokenTypeIdentifierType``."""

from typing import Literal, TypeAlias

TokenTypeIdentifierType: TypeAlias = Literal[
    "ACCESS_TOKEN",
    "ID_TOKEN",
    "SAML2",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TokenTypeIdentifierType) -> str:
    return value
