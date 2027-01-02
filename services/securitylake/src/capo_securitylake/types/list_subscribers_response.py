"""Generated from Smithy shape ``com.amazonaws.securitylake#ListSubscribersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.next_token
    import capo_securitylake.types.subscriber_resource_list


class ListSubscribersResponse(TypedDict, closed=True):
    subscribers: NotRequired[
        "capo_securitylake.types.subscriber_resource_list.SubscriberResourceList"
    ]
    """<p>The subscribers available for the specified Security Lake account ID.</p>"""
    next_token: NotRequired["capo_securitylake.types.next_token.NextToken"]
    """<p>If nextToken is returned, there are more results available. You can repeat the call using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubscribersResponse:
    out: ListSubscribersResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscribers") is not None:
        import capo_securitylake.types.subscriber_resource_list

        out["subscribers"] = (
            capo_securitylake.types.subscriber_resource_list._deserialize_json(
                data["subscribers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
