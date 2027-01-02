"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DatabaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.database

DatabaseList: TypeAlias = list["capo_timestream_write.types.database.Database"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DatabaseList:
    import capo_timestream_write.types.database

    out: DatabaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_timestream_write.types.database._deserialize_aws_json_1_0(item))
    return out
