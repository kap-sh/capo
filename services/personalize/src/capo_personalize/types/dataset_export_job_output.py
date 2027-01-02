"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetExportJobOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_personalize.errors import DeserializationError

if TYPE_CHECKING:
    import capo_personalize.types.s3_data_config


class DatasetExportJobOutput(TypedDict, closed=True):
    s3_data_destination: "capo_personalize.types.s3_data_config.S3DataConfig"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetExportJobOutput) -> dict:
    out: dict = {}
    import capo_personalize.types.s3_data_config

    out["s3DataDestination"] = (
        capo_personalize.types.s3_data_config._serialize_aws_json_1_1(
            value["s3_data_destination"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DatasetExportJobOutput:
    out: DatasetExportJobOutput = {}  # type: ignore[typeddict-item]
    if data.get("s3DataDestination") is not None:
        import capo_personalize.types.s3_data_config

        out["s3_data_destination"] = (
            capo_personalize.types.s3_data_config._deserialize_aws_json_1_1(
                data["s3DataDestination"]
            )
        )
    else:
        raise DeserializationError(
            "DatasetExportJobOutput.s3_data_destination required"
        )
    return out
