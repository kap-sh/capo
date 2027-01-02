"""Generated from Smithy shape ``com.amazonaws.redshiftdata#StatementStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.statement_string

StatementStringList: TypeAlias = list[
    "capo_redshift_data.types.statement_string.StatementString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatementStringList:
    return [item for item in data if item is not None]
