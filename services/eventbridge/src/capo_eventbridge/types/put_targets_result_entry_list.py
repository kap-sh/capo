"""Generated from Smithy shape ``com.amazonaws.eventbridge#PutTargetsResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.put_targets_result_entry

PutTargetsResultEntryList: TypeAlias = list[
    "capo_eventbridge.types.put_targets_result_entry.PutTargetsResultEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PutTargetsResultEntryList:
    import capo_eventbridge.types.put_targets_result_entry

    out: PutTargetsResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_eventbridge.types.put_targets_result_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
