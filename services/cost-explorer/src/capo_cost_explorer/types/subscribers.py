"""Generated from Smithy shape ``com.amazonaws.costexplorer#Subscribers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.subscriber

Subscribers: TypeAlias = list["capo_cost_explorer.types.subscriber.Subscriber"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Subscribers) -> list:
    import capo_cost_explorer.types.subscriber

    out: list = []
    for item in value:
        out.append(capo_cost_explorer.types.subscriber._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Subscribers:
    import capo_cost_explorer.types.subscriber

    out: Subscribers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.subscriber._deserialize_aws_json_1_1(item))
    return out
