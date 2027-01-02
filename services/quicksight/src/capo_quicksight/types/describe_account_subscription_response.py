"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAccountSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.account_info
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeAccountSubscriptionResponse(TypedDict, closed=True):
    account_info: NotRequired["capo_quicksight.types.account_info.AccountInfo"]
    """<p>A structure that contains the following elements:</p> <ul> <li> <p>Your Quick Sight account name.</p> </li> <li> <p>The edition of Quick Sight that your account is using.</p> </li> <li> <p>The notification email address that is associated with the Amazon Quick Sight account. </p> </li> <li> <p>The authentication type of the Quick Sight account.</p> </li> <li> <p>The status of the Quick Sight account's subscription.</p> </li> </ul>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAccountSubscriptionResponse:
    out: DescribeAccountSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountInfo") is not None:
        import capo_quicksight.types.account_info

        out["account_info"] = capo_quicksight.types.account_info._deserialize_json(
            data["AccountInfo"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
