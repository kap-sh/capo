"""Generated from Smithy shape ``com.amazonaws.glue#ErrorByName``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.name_string

ErrorByName: TypeAlias = dict[
    "capo_glue.types.name_string.NameString", "capo_glue.types.error_detail.ErrorDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ErrorByName:
    out: ErrorByName = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_glue.types.error_detail

        out[key] = capo_glue.types.error_detail._deserialize_aws_json_1_1(value)
    return out
