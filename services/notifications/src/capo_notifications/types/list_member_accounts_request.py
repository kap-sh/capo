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
def serialize_json(value: ListMemberAccountsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMemberAccountsRequest:
    out: ListMemberAccountsRequest = {}  # type: ignore[typeddict-item]
    if data.get("notificationConfigurationArn") is not None:
        out["notification_configuration_arn"] = data["notificationConfigurationArn"]
    else:
        out["notification_configuration_arn"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("memberAccount") is not None:
        out["member_account"] = data["memberAccount"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    return out
