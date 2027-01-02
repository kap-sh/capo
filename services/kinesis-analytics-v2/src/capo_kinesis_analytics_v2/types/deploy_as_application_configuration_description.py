"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DeployAsApplicationConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis_analytics_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.s3_content_base_location_description


class DeployAsApplicationConfigurationDescription(TypedDict, closed=True):
    s3_content_location_description: "capo_kinesis_analytics_v2.types.s3_content_base_location_description.S3ContentBaseLocationDescription"
    """<p>The location that holds the data required to specify an Amazon Data Analytics application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DeployAsApplicationConfigurationDescription:
    out: DeployAsApplicationConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("S3ContentLocationDescription") is not None:
        import capo_kinesis_analytics_v2.types.s3_content_base_location_description

        out["s3_content_location_description"] = (
            capo_kinesis_analytics_v2.types.s3_content_base_location_description._deserialize_aws_json_1_1(
                data["S3ContentLocationDescription"]
            )
        )
    else:
        raise DeserializationError(
            "DeployAsApplicationConfigurationDescription.s3_content_location_description required"
        )
    return out
