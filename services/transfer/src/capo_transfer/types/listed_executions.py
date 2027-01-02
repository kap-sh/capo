"""Generated from Smithy shape ``com.amazonaws.transfer#ListedExecutions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.listed_execution

ListedExecutions: TypeAlias = list[
    "capo_transfer.types.listed_execution.ListedExecution"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListedExecutions:
    import capo_transfer.types.listed_execution

    out: ListedExecutions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.listed_execution._deserialize_aws_json_1_1(item))
    return out
