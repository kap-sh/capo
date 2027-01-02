"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#InstanceUserSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.arn
    import capo_license_manager_user_subscriptions.types.identity_provider


class InstanceUserSummary(TypedDict, closed=True):
    username: "str"
    """<p>The user name from the identity provider for the user.</p>"""
    instance_id: "str"
    """<p>The ID of the EC2 instance that provides user-based subscriptions.</p>"""
    identity_provider: "capo_license_manager_user_subscriptions.types.identity_provider.IdentityProvider"
    """<p>The <code>IdentityProvider</code> resource specifies details about the identity provider.</p>"""
    status: "str"
    """<p>The status of a user associated with an EC2 instance.</p>"""
    instance_user_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The Amazon Resource Name (ARN) that identifies the instance user.</p>"""
    status_message: NotRequired["str"]
    """<p>The status message for users of an EC2 instance.</p>"""
    domain: NotRequired["str"]
    """<p>The domain name of the Active Directory that contains the user information for the product subscription.</p>"""
    association_date: NotRequired["str"]
    """<p>The date a user was associated with an EC2 instance.</p>"""
    disassociation_date: NotRequired["str"]
    """<p>The date a user was disassociated from an EC2 instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceUserSummary:
    out: InstanceUserSummary = {}  # type: ignore[typeddict-item]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    else:
        out["username"] = ""
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("IdentityProvider") is not None:
        import capo_license_manager_user_subscriptions.types.identity_provider

        out["identity_provider"] = (
            capo_license_manager_user_subscriptions.types.identity_provider._deserialize_json(
                data["IdentityProvider"]
            )
        )
    else:
        out["identity_provider"] = {"$unknown": {"name": ""}}
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = ""
    if data.get("InstanceUserArn") is not None:
        out["instance_user_arn"] = data["InstanceUserArn"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("AssociationDate") is not None:
        out["association_date"] = data["AssociationDate"]
    if data.get("DisassociationDate") is not None:
        out["disassociation_date"] = data["DisassociationDate"]
    return out
