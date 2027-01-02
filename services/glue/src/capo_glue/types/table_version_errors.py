"""Generated from Smithy shape ``com.amazonaws.glue#TableVersionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.table_version_error

TableVersionErrors: TypeAlias = list[
    "capo_glue.types.table_version_error.TableVersionError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TableVersionErrors:
    import capo_glue.types.table_version_error

    out: TableVersionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.table_version_error._deserialize_aws_json_1_1(item))
    return out
