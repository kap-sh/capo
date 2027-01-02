"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfFailoverCondition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.failover_condition

__listOfFailoverCondition: TypeAlias = list[
    "capo_medialive.types.failover_condition.FailoverCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfFailoverCondition) -> list:
    import capo_medialive.types.failover_condition

    out: list = []
    for item in value:
        out.append(capo_medialive.types.failover_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfFailoverCondition:
    import capo_medialive.types.failover_condition

    out: __listOfFailoverCondition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.failover_condition._deserialize_json(item))
    return out
