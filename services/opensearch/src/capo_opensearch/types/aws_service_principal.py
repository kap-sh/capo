"""Generated from Smithy shape ``com.amazonaws.opensearch#AWSServicePrincipal``."""

from typing import Literal, TypeAlias

AWSServicePrincipal: TypeAlias = Literal["application.opensearchservice.amazonaws.com",]


# --- restJson1 ser/de ---
def _serialize_json(value: AWSServicePrincipal) -> str:
    return value
