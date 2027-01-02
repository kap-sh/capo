"""Generated from Smithy shape ``com.amazonaws.notifications#ListMemberAccountsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_notifications.types.account_id
    import capo_notifications.types.member_account_notification_configuration_status
    import capo_notifications.types.next_token
    import capo_notifications.types.notification_configuration_arn
    import capo_notifications.types.organizational_unit_id


class ListMemberAccountsRequest(TypedDict, closed=True):
    notification_configuration_arn: "capo_notifications.types.notification_configuration_arn.NotificationConfigurationArn"
    """<p>The Amazon Resource Name (ARN) of the notification configuration used to filter the member accounts.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call. Valid values are 1-100.</p>"""
    next_token: NotRequired["capo_notifications.types.next_token.NextToken"]
    """<p>The token for the next page of results. Use the value returned in the previous response.</p>"""
    member_account: NotRequired["capo_notifications.types.account_id.AccountId"]
    """<p>The member account identifier used to filter the results.</p>"""
    status: NotRequired[
        "capo_notifications.types.member_account_notification_configuration_status.MemberAccountNotificationConfigurationStatus"
    ]
    """<p>The status used to filter the member accounts.</p>"""
    organizational_unit_id: NotRequired[
        "capo_notifications.types.organizational_unit_id.OrganizationalUnitId"
    ]
    """<p>The organizational unit ID used to filter the member accounts.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListMemberAccountsRequest) -> dict:
    out: dict = {}
    return out
