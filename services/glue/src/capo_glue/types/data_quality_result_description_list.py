"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityResultDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_result_description

DataQualityResultDescriptionList: TypeAlias = list[
    "capo_glue.types.data_quality_result_description.DataQualityResultDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataQualityResultDescriptionList:
    import capo_glue.types.data_quality_result_description

    out: DataQualityResultDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.data_quality_result_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
