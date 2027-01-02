"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#URLPatternListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.url_pattern_type

URLPatternListType: TypeAlias = list[
    "capo_cognito_identity_provider.types.url_pattern_type.URLPatternType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: URLPatternListType) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> URLPatternListType:
    return [item for item in data if item is not None]
