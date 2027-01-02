"""Generated from Smithy shape ``com.amazonaws.workmail#GroupIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.group_identifier

GroupIdentifiers: TypeAlias = list[
    "capo_workmail.types.group_identifier.GroupIdentifier"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GroupIdentifiers:
    import capo_workmail.types.group_identifier

    out: GroupIdentifiers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workmail.types.group_identifier._deserialize_aws_json_1_1(item))
    return out
