"""Generated from Smithy shape ``com.amazonaws.mq#DescribeBrokerInstanceOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer_min5_max100
    import capo_mq.types.__list_of_broker_instance_option
    import capo_mq.types.__string


class DescribeBrokerInstanceOptionsResponse(TypedDict, closed=True):
    broker_instance_options: NotRequired[
        "capo_mq.types.__list_of_broker_instance_option.__listOfBrokerInstanceOption"
    ]
    """<p>List of available broker instance options.</p>"""
    max_results: NotRequired["capo_mq.types.__integer_min5_max100.__integerMin5Max100"]
    """<p>Required. The maximum number of instance options that can be returned per page (20 by default). This value must be an integer from 5 to 100.</p>"""
    next_token: NotRequired["capo_mq.types.__string.__string"]
    """<p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBrokerInstanceOptionsResponse:
    out: DescribeBrokerInstanceOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("brokerInstanceOptions") is not None:
        import capo_mq.types.__list_of_broker_instance_option

        out["broker_instance_options"] = (
            capo_mq.types.__list_of_broker_instance_option._deserialize_json(
                data["brokerInstanceOptions"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
