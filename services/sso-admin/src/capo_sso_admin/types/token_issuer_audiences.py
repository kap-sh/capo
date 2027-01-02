"""Generated from Smithy shape ``com.amazonaws.ssoadmin#TokenIssuerAudiences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.token_issuer_audience

TokenIssuerAudiences: TypeAlias = list[
    "capo_sso_admin.types.token_issuer_audience.TokenIssuerAudience"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TokenIssuerAudiences) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TokenIssuerAudiences:
    return [item for item in data if item is not None]
