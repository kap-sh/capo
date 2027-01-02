"""Generated from Smithy shape ``com.amazonaws.glue#ConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.connection

ConnectionList: TypeAlias = list["capo_glue.types.connection.Connection"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectionList:
    import capo_glue.types.connection

    out: ConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.connection._deserialize_aws_json_1_1(item))
    return out
