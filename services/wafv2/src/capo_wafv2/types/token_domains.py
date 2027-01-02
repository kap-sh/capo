"""Generated from Smithy shape ``com.amazonaws.wafv2#TokenDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.token_domain

TokenDomains: TypeAlias = list["capo_wafv2.types.token_domain.TokenDomain"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TokenDomains) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TokenDomains:
    return [item for item in data if item is not None]
