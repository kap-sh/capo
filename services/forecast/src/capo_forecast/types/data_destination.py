"""Generated from Smithy shape ``com.amazonaws.forecast#DataDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_forecast.errors import DeserializationError

if TYPE_CHECKING:
    import capo_forecast.types.s3_config


class DataDestination(TypedDict, closed=True):
    s3_config: "capo_forecast.types.s3_config.S3Config"
    """<p>The path to an Amazon Simple Storage Service (Amazon S3) bucket along with the credentials to access the bucket.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataDestination) -> dict:
    out: dict = {}
    import capo_forecast.types.s3_config

    out["S3Config"] = capo_forecast.types.s3_config._serialize_aws_json_1_1(
        value["s3_config"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DataDestination:
    out: DataDestination = {}  # type: ignore[typeddict-item]
    if data.get("S3Config") is not None:
        import capo_forecast.types.s3_config

        out["s3_config"] = capo_forecast.types.s3_config._deserialize_aws_json_1_1(
            data["S3Config"]
        )
    else:
        raise DeserializationError("DataDestination.s3_config required")
    return out
