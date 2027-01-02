"""Generated from Smithy shape ``com.amazonaws.mq#__listOfBrokerInstance``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.broker_instance

__listOfBrokerInstance: TypeAlias = list["capo_mq.types.broker_instance.BrokerInstance"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfBrokerInstance:
    import capo_mq.types.broker_instance

    out: __listOfBrokerInstance = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.broker_instance._deserialize_json(item))
    return out
