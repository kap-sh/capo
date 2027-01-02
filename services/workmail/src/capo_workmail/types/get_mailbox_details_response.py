"""Generated from Smithy shape ``com.amazonaws.workmail#GetMailboxDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mailbox_quota
    import capo_workmail.types.mailbox_size


class GetMailboxDetailsResponse(TypedDict, closed=True):
    mailbox_quota: NotRequired["capo_workmail.types.mailbox_quota.MailboxQuota"]
    """<p>The maximum allowed mailbox size, in MB, for the specified user.</p>"""
    mailbox_size: "capo_workmail.types.mailbox_size.MailboxSize"
    """<p>The current mailbox size, in MB, for the specified user.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMailboxDetailsResponse:
    out: GetMailboxDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MailboxQuota") is not None:
        out["mailbox_quota"] = data["MailboxQuota"]
    if data.get("MailboxSize") is not None:
        out["mailbox_size"] = float(data["MailboxSize"])
    else:
        out["mailbox_size"] = 0
    return out
