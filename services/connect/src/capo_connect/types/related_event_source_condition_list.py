"""Generated from Smithy shape ``com.amazonaws.connect#RelatedEventSourceConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.related_event_source_condition

RelatedEventSourceConditionList: TypeAlias = list[
    "capo_connect.types.related_event_source_condition.RelatedEventSourceCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedEventSourceConditionList) -> list:
    import capo_connect.types.related_event_source_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.related_event_source_condition._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RelatedEventSourceConditionList:
    import capo_connect.types.related_event_source_condition

    out: RelatedEventSourceConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.related_event_source_condition._deserialize_json(item)
        )
    return out
