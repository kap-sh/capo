"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityObservations``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_observation

DataQualityObservations: TypeAlias = list[
    "capo_glue.types.data_quality_observation.DataQualityObservation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityObservations) -> list:
    import capo_glue.types.data_quality_observation

    out: list = []
    for item in value:
        out.append(
            capo_glue.types.data_quality_observation._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DataQualityObservations:
    import capo_glue.types.data_quality_observation

    out: DataQualityObservations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.data_quality_observation._deserialize_aws_json_1_1(item)
        )
    return out


def _redact_sensitive(value: DataQualityObservations) -> list[Any]:
    import capo_glue.types.data_quality_observation

    return [
        capo_glue.types.data_quality_observation._redact_sensitive(item)
        for item in value
    ]
