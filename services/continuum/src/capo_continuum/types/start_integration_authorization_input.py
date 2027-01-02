"""Generated from Smithy shape ``com.amazonaws.continuum#StartIntegrationAuthorizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.integration_authorization_provider_type
    import capo_continuum.types.integration_name


class StartIntegrationAuthorizationInput(TypedDict, closed=True):
    provider_type: "capo_continuum.types.integration_authorization_provider_type.IntegrationAuthorizationProviderType"
    """<p>Provider to authorize.</p>"""
    name: NotRequired["capo_continuum.types.integration_name.IntegrationName"]
    """<p>The name of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartIntegrationAuthorizationInput) -> dict:
    out: dict = {}
    import capo_continuum.types.integration_authorization_provider_type

    out["providerType"] = (
        capo_continuum.types.integration_authorization_provider_type._serialize_json(
            value["provider_type"]
        )
    )
    if "name" in value:
        out["name"] = value["name"]
    return out
