"""Generated from Smithy shape ``com.amazonaws.ses#BulkEmailStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

BulkEmailStatus: TypeAlias = Literal[
    "Success",
    "MessageRejected",
    "MailFromDomainNotVerified",
    "ConfigurationSetDoesNotExist",
    "TemplateDoesNotExist",
    "AccountSuspended",
    "AccountThrottled",
    "AccountDailyQuotaExceeded",
    "InvalidSendingPoolName",
    "AccountSendingPaused",
    "ConfigurationSetSendingPaused",
    "InvalidParameterValue",
    "TransientFailure",
    "Failed",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> BulkEmailStatus:
    return cast(BulkEmailStatus, text)


def deserialize_query(el: Element) -> BulkEmailStatus:
    return from_query_text(el.text or "")
