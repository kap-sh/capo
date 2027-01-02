"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadAccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.aws_account_id

WorkloadAccountIds: TypeAlias = list[
    "capo_wellarchitected.types.aws_account_id.AwsAccountId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadAccountIds) -> list:
    return list(value)


def _deserialize_json(data: list) -> WorkloadAccountIds:
    return [item for item in data if item is not None]
