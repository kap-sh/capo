"""Generated from Smithy shape ``com.amazonaws.mq#__listOfBrokerSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.broker_summary

__listOfBrokerSummary: TypeAlias = list["capo_mq.types.broker_summary.BrokerSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBrokerSummary:
    import capo_mq.types.broker_summary

    out: __listOfBrokerSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.broker_summary._deserialize_json(item))
    return out
