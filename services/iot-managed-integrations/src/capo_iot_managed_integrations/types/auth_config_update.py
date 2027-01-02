"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#AuthConfigUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.general_authorization_update
    import capo_iot_managed_integrations.types.o_auth_update


class AuthConfigUpdate(TypedDict, closed=True):
    o_auth_update: NotRequired[
        "capo_iot_managed_integrations.types.o_auth_update.OAuthUpdate"
    ]
    """<p>The updated OAuth configuration settings for the authentication configuration.</p>"""
    general_authorization_update: NotRequired[
        "capo_iot_managed_integrations.types.general_authorization_update.GeneralAuthorizationUpdate"
    ]
    """<p>The General Authorization update information containing authorization materials to add or update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthConfigUpdate) -> dict:
    out: dict = {}
    if "o_auth_update" in value:
        import capo_iot_managed_integrations.types.o_auth_update

        out["oAuthUpdate"] = (
            capo_iot_managed_integrations.types.o_auth_update._serialize_json(
                value["o_auth_update"]
            )
        )
    if "general_authorization_update" in value:
        import capo_iot_managed_integrations.types.general_authorization_update

        out["GeneralAuthorizationUpdate"] = (
            capo_iot_managed_integrations.types.general_authorization_update._serialize_json(
                value["general_authorization_update"]
            )
        )
    return out
