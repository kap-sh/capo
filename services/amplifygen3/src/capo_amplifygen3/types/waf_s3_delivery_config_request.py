"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafS3DeliveryConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.sampling_percentage
    import capo_amplifygen3.types.waf_log_scope
    import capo_amplifygen3.types.waf_s3_delivery_status


class WafS3DeliveryConfigRequest(TypedDict, closed=True):
    status: "capo_amplifygen3.types.waf_s3_delivery_status.WafS3DeliveryStatus"
    """<p>The status of the resource.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of requests to log.</p>"""
    scope: NotRequired["capo_amplifygen3.types.waf_log_scope.WafLogScope"]
    """<p>The scope that the setting applies to.</p>"""
    bucket_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Amazon S3 bucket. If you specify a different bucket while S3 delivery is enabled, delivery moves to that bucket. Logs written during the move may be lost.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WafS3DeliveryConfigRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.waf_s3_delivery_status

    out["Status"] = capo_amplifygen3.types.waf_s3_delivery_status.serialize_json(
        value["status"]
    )
    if "sampling_rate" in value:
        out["SamplingRate"] = value["sampling_rate"]
    if "scope" in value:
        import capo_amplifygen3.types.waf_log_scope

        out["Scope"] = capo_amplifygen3.types.waf_log_scope.serialize_json(
            value["scope"]
        )
    if "bucket_arn" in value:
        out["BucketArn"] = value["bucket_arn"]
    return out


def deserialize_json(data: dict) -> WafS3DeliveryConfigRequest:
    out: WafS3DeliveryConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.waf_s3_delivery_status

        out["status"] = capo_amplifygen3.types.waf_s3_delivery_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.waf_s3_delivery_status.WafS3DeliveryStatus", ""
        )
    if data.get("SamplingRate") is not None:
        out["sampling_rate"] = data["SamplingRate"]
    if data.get("Scope") is not None:
        import capo_amplifygen3.types.waf_log_scope

        out["scope"] = capo_amplifygen3.types.waf_log_scope.deserialize_json(
            data["Scope"]
        )
    if data.get("BucketArn") is not None:
        out["bucket_arn"] = data["BucketArn"]
    return out
