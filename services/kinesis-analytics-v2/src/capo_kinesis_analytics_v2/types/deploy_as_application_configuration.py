"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DeployAsApplicationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.s3_content_base_location


class DeployAsApplicationConfiguration(TypedDict, closed=True):
    s3_content_location: (
        "capo_kinesis_analytics_v2.types.s3_content_base_location.S3ContentBaseLocation"
    )
    """<p>The description of an Amazon S3 object that contains the Amazon Data Analytics application, including the Amazon Resource Name (ARN) of the S3 bucket, the name of the Amazon S3 object that contains the data, and the version number of the Amazon S3 object that contains the data. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeployAsApplicationConfiguration) -> dict:
    out: dict = {}
    import capo_kinesis_analytics_v2.types.s3_content_base_location

    out["S3ContentLocation"] = (
        capo_kinesis_analytics_v2.types.s3_content_base_location._serialize_aws_json_1_1(
            value["s3_content_location"]
        )
    )
    return out
