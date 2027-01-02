"""Generated from Smithy shape ``com.amazonaws.glue#AnnotationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.statistic_annotation

AnnotationList: TypeAlias = list[
    "capo_glue.types.statistic_annotation.StatisticAnnotation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnnotationList:
    import capo_glue.types.statistic_annotation

    out: AnnotationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.statistic_annotation._deserialize_aws_json_1_1(item))
    return out
