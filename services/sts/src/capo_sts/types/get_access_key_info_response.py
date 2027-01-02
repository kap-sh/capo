"""Generated from Smithy shape ``com.amazonaws.sts#GetAccessKeyInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.account_type


class GetAccessKeyInfoResponse(TypedDict, closed=True):
    account: NotRequired["capo_sts.types.account_type.accountType"]
    """<p>The number used to identify the Amazon Web Services account.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetAccessKeyInfoResponse:
    out: GetAccessKeyInfoResponse = {}  # type: ignore[typeddict-item]
    child_account = el.find("Account")
    if child_account is not None:
        out["account"] = str(child_account.text or "")
    return out
