"""Generated from Smithy shape ``com.amazonaws.personalize#BatchSegmentJobInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_personalize.errors import DeserializationError

if TYPE_CHECKING:
    import capo_personalize.types.s3_data_config


class BatchSegmentJobInput(TypedDict, closed=True):
    s3_data_source: "capo_personalize.types.s3_data_config.S3DataConfig"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchSegmentJobInput) -> dict:
    out: dict = {}
    import capo_personalize.types.s3_data_config

    out["s3DataSource"] = capo_personalize.types.s3_data_config._serialize_aws_json_1_1(
        value["s3_data_source"]
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BatchSegmentJobInput:
    out: BatchSegmentJobInput = {}  # type: ignore[typeddict-item]
    if data.get("s3DataSource") is not None:
        import capo_personalize.types.s3_data_config

        out["s3_data_source"] = (
            capo_personalize.types.s3_data_config._deserialize_aws_json_1_1(
                data["s3DataSource"]
            )
        )
    else:
        raise DeserializationError("BatchSegmentJobInput.s3_data_source required")
    return out
