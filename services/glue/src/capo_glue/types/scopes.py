"""Generated from Smithy shape ``com.amazonaws.glue#Scopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.scope_value

Scopes: TypeAlias = list["capo_glue.types.scope_value.ScopeValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Scopes) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Scopes:
    return [item for item in data if item is not None]
