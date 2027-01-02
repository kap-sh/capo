"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#AssociateUserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.identity_provider
    import capo_license_manager_user_subscriptions.types.tags


class AssociateUserRequest(TypedDict, closed=True):
    username: "str"
    """<p>The user name from the identity provider.</p>"""
    instance_id: "str"
    """<p>The ID of the EC2 instance that provides the user-based subscription.</p>"""
    identity_provider: "capo_license_manager_user_subscriptions.types.identity_provider.IdentityProvider"
    """<p>The identity provider for the user.</p>"""
    domain: NotRequired["str"]
    """<p>The domain name of the Active Directory that contains information for the user to associate.</p>"""
    tags: NotRequired["capo_license_manager_user_subscriptions.types.tags.Tags"]
    """<p>The tags that apply for the user association.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateUserRequest) -> dict:
    out: dict = {}
    out["Username"] = value["username"]
    out["InstanceId"] = value["instance_id"]
    import capo_license_manager_user_subscriptions.types.identity_provider

    out["IdentityProvider"] = (
        capo_license_manager_user_subscriptions.types.identity_provider._serialize_json(
            value["identity_provider"]
        )
    )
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


def _redact_sensitive(value: AssociateUserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
