"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseS3DeliveryConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_s3_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class DatabaseS3DeliveryConfigRequest(TypedDict, closed=True):
    status: (
        "capo_amplifygen3.types.database_s3_delivery_status.DatabaseS3DeliveryStatus"
    )
    """<p>Specifies whether to deliver database logs to Amazon S3.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of database log lines to deliver to Amazon S3. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored.</p>"""
    bucket_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket to deliver the database logs to. Required when Status is ENABLED, unless a bucket is already stored. If you omit this, the stored bucket is used. If you specify a different bucket, delivery moves to that bucket.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseS3DeliveryConfigRequest) -> dict:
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


def deserialize_json(data: dict) -> DatabaseS3DeliveryConfigRequest:
    out: DatabaseS3DeliveryConfigRequest = {}  # type: ignore[typeddict-item]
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
