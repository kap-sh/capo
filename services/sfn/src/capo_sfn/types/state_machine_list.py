"""Generated from Smithy shape ``com.amazonaws.sfn#StateMachineList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.state_machine_list_item

StateMachineList: TypeAlias = list[
    "capo_sfn.types.state_machine_list_item.StateMachineListItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StateMachineList:
    import capo_sfn.types.state_machine_list_item

    out: StateMachineList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sfn.types.state_machine_list_item._deserialize_aws_json_1_0(item)
        )
    return out
