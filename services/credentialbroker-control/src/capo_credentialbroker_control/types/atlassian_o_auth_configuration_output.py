"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AtlassianOAuthConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_authentication_configuration_output
    import capo_credentialbroker_control.types.o_auth_discovery


class AtlassianOAuthConfigurationOutput(TypedDict, closed=True):
    oauth_discovery: NotRequired[
        "capo_credentialbroker_control.types.o_auth_discovery.OAuthDiscovery"
    ]
    client_authentication_configuration: NotRequired[
        "capo_credentialbroker_control.types.client_authentication_configuration_output.ClientAuthenticationConfigurationOutput"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AtlassianOAuthConfigurationOutput:
    out: AtlassianOAuthConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("oauthDiscovery") is not None:
        import capo_credentialbroker_control.types.o_auth_discovery

        out["oauth_discovery"] = (
            capo_credentialbroker_control.types.o_auth_discovery._deserialize_json(
                data["oauthDiscovery"]
            )
        )
    if data.get("clientAuthenticationConfiguration") is not None:
        import capo_credentialbroker_control.types.client_authentication_configuration_output

        out["client_authentication_configuration"] = (
            capo_credentialbroker_control.types.client_authentication_configuration_output._deserialize_json(
                data["clientAuthenticationConfiguration"]
            )
        )
    return out
