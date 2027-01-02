"""Generated from Smithy shape ``com.amazonaws.quicksight#AccountInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.edition
    import capo_quicksight.types.string


class AccountInfo(TypedDict, closed=True):
    account_name: NotRequired["capo_quicksight.types.string.String"]
    """<p>The account name that you provided for the Amazon Quick Sight subscription in your Amazon Web Services account. You create this name when you sign up for Quick. It's unique over all of Amazon Web Services, and it appears only when users sign in.</p>"""
    edition: NotRequired["capo_quicksight.types.edition.Edition"]
    """<p>The edition of your Quick Sight account.</p>"""
    notification_email: NotRequired["capo_quicksight.types.string.String"]
    """<p>The email address that will be used for Quick Sight to send notifications regarding your Amazon Web Services account or Quick Sight subscription.</p>"""
    authentication_type: NotRequired["capo_quicksight.types.string.String"]
    """<p>The way that your Amazon Quick Sight account is authenticated.</p>"""
    account_subscription_status: NotRequired["capo_quicksight.types.string.String"]
    """<p>The status of your account subscription.</p>"""
    iam_identity_center_instance_arn: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the IAM Identity Center instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountInfo:
    out: AccountInfo = {}  # type: ignore[typeddict-item]
    if data.get("AccountName") is not None:
        out["account_name"] = data["AccountName"]
    if data.get("Edition") is not None:
        import capo_quicksight.types.edition

        out["edition"] = capo_quicksight.types.edition._deserialize_json(
            data["Edition"]
        )
    if data.get("NotificationEmail") is not None:
        out["notification_email"] = data["NotificationEmail"]
    if data.get("AuthenticationType") is not None:
        out["authentication_type"] = data["AuthenticationType"]
    if data.get("AccountSubscriptionStatus") is not None:
        out["account_subscription_status"] = data["AccountSubscriptionStatus"]
    if data.get("IAMIdentityCenterInstanceArn") is not None:
        out["iam_identity_center_instance_arn"] = data["IAMIdentityCenterInstanceArn"]
    return out
