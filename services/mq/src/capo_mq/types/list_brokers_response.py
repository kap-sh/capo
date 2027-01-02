"""Generated from Smithy shape ``com.amazonaws.mq#ListBrokersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__list_of_broker_summary
    import capo_mq.types.__string


class ListBrokersResponse(TypedDict, closed=True):
    broker_summaries: NotRequired[
        "capo_mq.types.__list_of_broker_summary.__listOfBrokerSummary"
    ]
    """<p>A list of information about all brokers.</p>"""
    next_token: NotRequired["capo_mq.types.__string.__string"]
    """<p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBrokersResponse:
    out: ListBrokersResponse = {}  # type: ignore[typeddict-item]
    if data.get("brokerSummaries") is not None:
        import capo_mq.types.__list_of_broker_summary

        out["broker_summaries"] = (
            capo_mq.types.__list_of_broker_summary._deserialize_json(
                data["brokerSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
