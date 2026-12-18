"""Generated from Smithy shape ``com.amazonaws.mq#DescribeBrokerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class DescribeBrokerRequest(TypedDict, closed=True):
    broker_id: "capo_mq.types.__string.__string"
    """<p>The unique ID that Amazon MQ generates for the broker.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeBrokerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeBrokerRequest:
    out: DescribeBrokerRequest = {}  # type: ignore[typeddict-item]
    if data.get("BrokerId") is not None:
        out["broker_id"] = data["BrokerId"]
    else:
        out["broker_id"] = ""
    return out
