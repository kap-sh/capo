"""Generated from Smithy shape ``com.amazonaws.continuum#IntegrationAuthorizationProviderType``."""

from typing import Literal, TypeAlias, cast

"""Provider accepted by StartIntegrationAuthorization. The authorization code the provider returns is redeemed by CreateIntegration's matching arm."""
IntegrationAuthorizationProviderType: TypeAlias = Literal["GITHUB",]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationAuthorizationProviderType) -> str:
    return value


def deserialize_json(data: str) -> IntegrationAuthorizationProviderType:
    return cast(IntegrationAuthorizationProviderType, data)
