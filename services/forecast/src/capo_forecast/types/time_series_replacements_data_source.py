"""Generated from Smithy shape ``com.amazonaws.forecast#TimeSeriesReplacementsDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_forecast.errors import DeserializationError

if TYPE_CHECKING:
    import capo_forecast.types.format
    import capo_forecast.types.s3_config
    import capo_forecast.types.schema
    import capo_forecast.types.timestamp_format


class TimeSeriesReplacementsDataSource(TypedDict, closed=True):
    s3_config: "capo_forecast.types.s3_config.S3Config"
    schema: "capo_forecast.types.schema.Schema"
    format: NotRequired["capo_forecast.types.format.Format"]
    """<p>The format of the replacement data, CSV or PARQUET.</p>"""
    timestamp_format: NotRequired[
        "capo_forecast.types.timestamp_format.TimestampFormat"
    ]
    """<p>The timestamp format of the replacement data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeSeriesReplacementsDataSource) -> dict:
    out: dict = {}
    import capo_forecast.types.s3_config

    out["S3Config"] = capo_forecast.types.s3_config._serialize_aws_json_1_1(
        value["s3_config"]
    )
    import capo_forecast.types.schema

    out["Schema"] = capo_forecast.types.schema._serialize_aws_json_1_1(value["schema"])
    if "format" in value:
        out["Format"] = value["format"]
    if "timestamp_format" in value:
        out["TimestampFormat"] = value["timestamp_format"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TimeSeriesReplacementsDataSource:
    out: TimeSeriesReplacementsDataSource = {}  # type: ignore[typeddict-item]
    if data.get("S3Config") is not None:
        import capo_forecast.types.s3_config

        out["s3_config"] = capo_forecast.types.s3_config._deserialize_aws_json_1_1(
            data["S3Config"]
        )
    else:
        raise DeserializationError(
            "TimeSeriesReplacementsDataSource.s3_config required"
        )
    if data.get("Schema") is not None:
        import capo_forecast.types.schema

        out["schema"] = capo_forecast.types.schema._deserialize_aws_json_1_1(
            data["Schema"]
        )
    else:
        raise DeserializationError("TimeSeriesReplacementsDataSource.schema required")
    if data.get("Format") is not None:
        out["format"] = data["Format"]
    if data.get("TimestampFormat") is not None:
        out["timestamp_format"] = data["TimestampFormat"]
    return out
