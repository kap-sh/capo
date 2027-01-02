"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#UpdateIdentityProviderSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_license_manager_user_subscriptions.errors import DeserializationError

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.identity_provider_summary


class UpdateIdentityProviderSettingsResponse(TypedDict, closed=True):
    identity_provider_summary: "capo_license_manager_user_subscriptions.types.identity_provider_summary.IdentityProviderSummary"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateIdentityProviderSettingsResponse:
    out: UpdateIdentityProviderSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityProviderSummary") is not None:
        import capo_license_manager_user_subscriptions.types.identity_provider_summary

        out["identity_provider_summary"] = (
            capo_license_manager_user_subscriptions.types.identity_provider_summary._deserialize_json(
                data["IdentityProviderSummary"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateIdentityProviderSettingsResponse.identity_provider_summary required"
        )
    return out
