"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityAnalyzerResults``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_analyzer_result

DataQualityAnalyzerResults: TypeAlias = list[
    "capo_glue.types.data_quality_analyzer_result.DataQualityAnalyzerResult"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityAnalyzerResults) -> list:
    import capo_glue.types.data_quality_analyzer_result

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.data_quality_analyzer_result._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DataQualityAnalyzerResults:
    import capo_glue.types.data_quality_analyzer_result

    out: DataQualityAnalyzerResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.data_quality_analyzer_result._deserialize_aws_json_1_1(item)
        )
    return out


def _redact_sensitive(value: DataQualityAnalyzerResults) -> list[Any]:
    import capo_glue.types.data_quality_analyzer_result

    return [
        capo_glue.types.data_quality_analyzer_result._redact_sensitive(item)
        for item in value
    ]
