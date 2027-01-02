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
def _from_query_text(text: str) -> BulkEmailStatus:
    return cast(BulkEmailStatus, text)


def _deserialize_query(el: Element) -> BulkEmailStatus:
    return _from_query_text(el.text or "")
