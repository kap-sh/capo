"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#HttpHeaderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.http_header

HttpHeaderList: TypeAlias = list[
    "capo_cognito_identity_provider.types.http_header.HttpHeader"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HttpHeaderList) -> list:
    import capo_cognito_identity_provider.types.http_header

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.http_header._serialize_aws_json_1_1(
                item
            )
        )
    return out
