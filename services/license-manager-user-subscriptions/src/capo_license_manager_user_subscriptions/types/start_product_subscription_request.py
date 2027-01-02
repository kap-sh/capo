"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#StartProductSubscriptionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.identity_provider
    import capo_license_manager_user_subscriptions.types.tags


class StartProductSubscriptionRequest(TypedDict, closed=True):
    username: "str"
    """<p>The user name from the identity provider of the user.</p>"""
    identity_provider: "capo_license_manager_user_subscriptions.types.identity_provider.IdentityProvider"
    """<p>An object that specifies details for the identity provider.</p>"""
    product: "str"
    """<p>The name of the user-based subscription product.</p> <p>Valid values: <code>VISUAL_STUDIO_ENTERPRISE</code> | <code>VISUAL_STUDIO_PROFESSIONAL</code> | <code>OFFICE_PROFESSIONAL_PLUS</code> | <code>OFFICE_STANDARD</code> | <code>REMOTE_DESKTOP_SERVICES</code> </p>"""
    domain: NotRequired["str"]
    """<p>The domain name of the Active Directory that contains the user for whom to start the product subscription.</p>"""
    tags: NotRequired["capo_license_manager_user_subscriptions.types.tags.Tags"]
    """<p>The tags that apply to the product subscription.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartProductSubscriptionRequest) -> dict:
    out: dict = {}
    out["Username"] = value["username"]
    import capo_license_manager_user_subscriptions.types.identity_provider

    out["IdentityProvider"] = (
        capo_license_manager_user_subscriptions.types.identity_provider._serialize_json(
            value["identity_provider"]
        )
    )
    out["Product"] = value["product"]
    if "domain" in value:
        out["Domain"] = value["domain"]
    if "tags" in value:
        import capo_license_manager_user_subscriptions.types.tags

        out["Tags"] = (
            capo_license_manager_user_subscriptions.types.tags._serialize_json(
                value["tags"]
            )
        )
    return out


def _redact_sensitive(value: StartProductSubscriptionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
