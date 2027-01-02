"""Generated from Smithy shape ``com.amazonaws.sfn#StateMachineVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.state_machine_version_list_item

StateMachineVersionList: TypeAlias = list[
    "capo_sfn.types.state_machine_version_list_item.StateMachineVersionListItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StateMachineVersionList:
    import capo_sfn.types.state_machine_version_list_item

    out: StateMachineVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sfn.types.state_machine_version_list_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
