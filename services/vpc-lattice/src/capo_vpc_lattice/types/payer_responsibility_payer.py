"""Generated from Smithy shape ``com.amazonaws.vpclattice#PayerResponsibilityPayer``."""

from typing import Literal, TypeAlias, cast

PayerResponsibilityPayer: TypeAlias = Literal[
    "VpcEndpointAccount",
    "ResourceGatewayAccount",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> PayerResponsibilityPayer:
    return cast(PayerResponsibilityPayer, data)
