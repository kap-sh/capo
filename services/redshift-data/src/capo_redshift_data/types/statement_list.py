"""Generated from Smithy shape ``com.amazonaws.redshiftdata#StatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_data.types.statement_data

StatementList: TypeAlias = list["capo_redshift_data.types.statement_data.StatementData"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatementList:
    import capo_redshift_data.types.statement_data

    out: StatementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_data.types.statement_data._deserialize_aws_json_1_1(item)
        )
    return out
