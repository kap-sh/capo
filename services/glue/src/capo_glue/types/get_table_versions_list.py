"""Generated from Smithy shape ``com.amazonaws.glue#GetTableVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.table_version

GetTableVersionsList: TypeAlias = list["capo_glue.types.table_version.TableVersion"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GetTableVersionsList:
    import capo_glue.types.table_version

    out: GetTableVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.table_version._deserialize_aws_json_1_1(item))
    return out
