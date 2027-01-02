"""Generated from Smithy shape ``com.amazonaws.glue#DatabaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.database

DatabaseList: TypeAlias = list["capo_glue.types.database.Database"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatabaseList:
    import capo_glue.types.database

    out: DatabaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.database._deserialize_aws_json_1_1(item))
    return out
