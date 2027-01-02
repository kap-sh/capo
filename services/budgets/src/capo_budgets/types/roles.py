"""Generated from Smithy shape ``com.amazonaws.budgets#Roles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.role

Roles: TypeAlias = list["capo_budgets.types.role.Role"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Roles) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Roles:
    return [item for item in data if item is not None]
