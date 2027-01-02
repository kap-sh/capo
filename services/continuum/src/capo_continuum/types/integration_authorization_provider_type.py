"""Generated from Smithy shape ``com.amazonaws.continuum#IntegrationAuthorizationProviderType``."""

from typing import Literal, TypeAlias

"""<p>Provider accepted by StartIntegrationAuthorization. The authorization code the provider returns is redeemed by CreateIntegration's matching arm.</p>"""
IntegrationAuthorizationProviderType: TypeAlias = Literal["GITHUB",]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegrationAuthorizationProviderType) -> str:
    return value
