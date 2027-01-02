"""Generated from Smithy shape ``com.amazonaws.pinpointemail#ListEmailIdentitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.identity_info_list
    import capo_pinpoint_email.types.next_token


class ListEmailIdentitiesResponse(TypedDict, closed=True):
    email_identities: NotRequired[
        "capo_pinpoint_email.types.identity_info_list.IdentityInfoList"
    ]
    """<p>An array that includes all of the identities associated with your Amazon Pinpoint account.</p>"""
    next_token: NotRequired["capo_pinpoint_email.types.next_token.NextToken"]
    """<p>A token that indicates that there are additional configuration sets to list. To view additional configuration sets, issue another request to <code>ListEmailIdentities</code>, and pass this token in the <code>NextToken</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEmailIdentitiesResponse:
    out: ListEmailIdentitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmailIdentities") is not None:
        import capo_pinpoint_email.types.identity_info_list

        out["email_identities"] = (
            capo_pinpoint_email.types.identity_info_list._deserialize_json(
                data["EmailIdentities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
