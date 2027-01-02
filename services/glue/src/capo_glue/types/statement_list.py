"""Generated from Smithy shape ``com.amazonaws.glue#StatementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.statement

StatementList: TypeAlias = list["capo_glue.types.statement.Statement"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StatementList:
    import capo_glue.types.statement

    out: StatementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.statement._deserialize_aws_json_1_1(item))
    return out
