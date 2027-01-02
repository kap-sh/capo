"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityResultsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_result

DataQualityResultsList: TypeAlias = list[
    "capo_glue.types.data_quality_result.DataQualityResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataQualityResultsList:
    import capo_glue.types.data_quality_result

    out: DataQualityResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.data_quality_result._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: DataQualityResultsList) -> list[Any]:
    import capo_glue.types.data_quality_result

    return [
        capo_glue.types.data_quality_result._redact_sensitive(item) for item in value
    ]
