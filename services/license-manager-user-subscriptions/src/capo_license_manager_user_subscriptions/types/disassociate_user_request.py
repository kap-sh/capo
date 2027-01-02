"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#DisassociateUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.arn
    import capo_license_manager_user_subscriptions.types.identity_provider


class DisassociateUserRequest(TypedDict, closed=True):
    username: NotRequired["str"]
    """<p>The user name from the Active Directory identity provider for the user.</p>"""
    instance_id: NotRequired["str"]
    """<p>The ID of the EC2 instance which provides user-based subscriptions.</p>"""
    identity_provider: NotRequired[
        "capo_license_manager_user_subscriptions.types.identity_provider.IdentityProvider"
    ]
    """<p>An object that specifies details for the Active Directory identity provider.</p>"""
    instance_user_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The Amazon Resource Name (ARN) of the user to disassociate from the EC2 instance.</p>"""
    domain: NotRequired["str"]
    """<p>The domain name of the Active Directory that contains information for the user to disassociate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateUserRequest) -> dict:
    out: dict = {}
    if "username" in value:
        out["Username"] = value["username"]
    if "instance_id" in value:
        out["InstanceId"] = value["instance_id"]
    if "identity_provider" in value:
        import capo_license_manager_user_subscriptions.types.identity_provider

        out["IdentityProvider"] = (
            capo_license_manager_user_subscriptions.types.identity_provider._serialize_json(
                value["identity_provider"]
            )
        )
    if "instance_user_arn" in value:
        out["InstanceUserArn"] = value["instance_user_arn"]
    if "domain" in value:
        out["Domain"] = value["domain"]
    return out
