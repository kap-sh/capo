"""Generated from Smithy shape ``com.amazonaws.support#CommunicationTypeOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.communication_type_options

CommunicationTypeOptionsList: TypeAlias = list[
    "capo_support.types.communication_type_options.CommunicationTypeOptions"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommunicationTypeOptionsList:
    import capo_support.types.communication_type_options

    out: CommunicationTypeOptionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_support.types.communication_type_options._deserialize_aws_json_1_1(
                item
            )
        )
    return out
