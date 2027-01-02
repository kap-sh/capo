"""Generated from Smithy shape ``com.amazonaws.glue#AnnotationErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.annotation_error

AnnotationErrorList: TypeAlias = list[
    "capo_glue.types.annotation_error.AnnotationError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnnotationErrorList:
    import capo_glue.types.annotation_error

    out: AnnotationErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.annotation_error._deserialize_aws_json_1_1(item))
    return out
