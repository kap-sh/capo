"""Generated from Smithy shape ``com.amazonaws.glue#BackfillErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.backfill_error

BackfillErrors: TypeAlias = list["capo_glue.types.backfill_error.BackfillError"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BackfillErrors:
    import capo_glue.types.backfill_error

    out: BackfillErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.backfill_error._deserialize_aws_json_1_1(item))
    return out
