"""Generated from Smithy shape ``com.amazonaws.workmail#TargetUsers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.entity_identifier

TargetUsers: TypeAlias = list["capo_workmail.types.entity_identifier.EntityIdentifier"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetUsers) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> TargetUsers:
    return [item for item in data if item is not None]
