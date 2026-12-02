"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseS3DeliveryConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_s3_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class DatabaseS3DeliveryConfig(TypedDict, closed=True):
    status: (
        "capo_amplifygen3.types.database_s3_delivery_status.DatabaseS3DeliveryStatus"
    )
    """<p>Specifies whether database logs are delivered to Amazon S3.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of database log lines that are delivered to Amazon S3, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.</p>"""
    bucket_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket that receives the database logs. The bucket is kept while delivery is DISABLED.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseS3DeliveryConfig) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.database_s3_delivery_status

    out["Status"] = capo_amplifygen3.types.database_s3_delivery_status.serialize_json(
        value["status"]
    )
    if "sampling_rate" in value:
        out["SamplingRate"] = value["sampling_rate"]
    if "bucket_arn" in value:
        out["BucketArn"] = value["bucket_arn"]
    return out


def deserialize_json(data: dict) -> DatabaseS3DeliveryConfig:
    out: DatabaseS3DeliveryConfig = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.database_s3_delivery_status

        out["status"] = (
            capo_amplifygen3.types.database_s3_delivery_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.database_s3_delivery_status.DatabaseS3DeliveryStatus",
            "",
        )
    if data.get("SamplingRate") is not None:
        out["sampling_rate"] = data["SamplingRate"]
    if data.get("BucketArn") is not None:
        out["bucket_arn"] = data["BucketArn"]
    return out
