"""Generated from Smithy shape ``com.amazonaws.personalize#EventParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.event_parameters

EventParametersList: TypeAlias = list[
    "capo_personalize.types.event_parameters.EventParameters"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventParametersList) -> list:
    import capo_personalize.types.event_parameters

    out: list = []
    for item in value:
        out.append(
            capo_personalize.types.event_parameters._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EventParametersList:
    import capo_personalize.types.event_parameters

    out: EventParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.event_parameters._deserialize_aws_json_1_1(item)
        )
    return out
