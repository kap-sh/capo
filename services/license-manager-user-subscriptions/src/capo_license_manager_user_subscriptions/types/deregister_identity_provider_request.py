"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#DeregisterIdentityProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.arn
    import capo_license_manager_user_subscriptions.types.identity_provider


class DeregisterIdentityProviderRequest(TypedDict, closed=True):
    identity_provider: NotRequired[
        "capo_license_manager_user_subscriptions.types.identity_provider.IdentityProvider"
    ]
    """<p>An object that specifies details for the Active Directory identity provider.</p>"""
    product: NotRequired["str"]
    """<p>The name of the user-based subscription product.</p> <p>Valid values: <code>VISUAL_STUDIO_ENTERPRISE</code> | <code>VISUAL_STUDIO_PROFESSIONAL</code> | <code>OFFICE_PROFESSIONAL_PLUS</code> | <code>OFFICE_STANDARD</code> | <code>REMOTE_DESKTOP_SERVICES</code> </p>"""
    identity_provider_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The Amazon Resource Name (ARN) that identifies the identity provider to deregister.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeregisterIdentityProviderRequest) -> dict:
    out: dict = {}
    if "identity_provider" in value:
        import capo_license_manager_user_subscriptions.types.identity_provider

        out["IdentityProvider"] = (
            capo_license_manager_user_subscriptions.types.identity_provider._serialize_json(
                value["identity_provider"]
            )
        )
    if "product" in value:
        out["Product"] = value["product"]
    if "identity_provider_arn" in value:
        out["IdentityProviderArn"] = value["identity_provider_arn"]
    return out
