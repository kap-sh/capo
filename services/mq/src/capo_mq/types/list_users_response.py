"""Generated from Smithy shape ``com.amazonaws.mq#ListUsersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer_min5_max100
    import capo_mq.types.__list_of_user_summary
    import capo_mq.types.__string


class ListUsersResponse(TypedDict, closed=True):
    broker_id: NotRequired["capo_mq.types.__string.__string"]
    """<p>Required. The unique ID that Amazon MQ generates for the broker.</p>"""
    max_results: NotRequired["capo_mq.types.__integer_min5_max100.__integerMin5Max100"]
    """<p>Required. The maximum number of ActiveMQ users that can be returned per page (20 by default). This value must be an integer from 5 to 100.</p>"""
    next_token: NotRequired["capo_mq.types.__string.__string"]
    """<p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>"""
    users: NotRequired["capo_mq.types.__list_of_user_summary.__listOfUserSummary"]
    """<p>Required. The list of all ActiveMQ usernames for the specified broker. Does not apply to RabbitMQ brokers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUsersResponse:
    out: ListUsersResponse = {}  # type: ignore[typeddict-item]
    if data.get("brokerId") is not None:
        out["broker_id"] = data["brokerId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("users") is not None:
        import capo_mq.types.__list_of_user_summary

        out["users"] = capo_mq.types.__list_of_user_summary._deserialize_json(
            data["users"]
        )
    return out
