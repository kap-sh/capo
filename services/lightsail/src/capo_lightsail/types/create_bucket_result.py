"""Generated from Smithy shape ``com.amazonaws.lightsail#CreateBucketResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.bucket
    import capo_lightsail.types.operation_list


class CreateBucketResult(TypedDict, closed=True):
    bucket: NotRequired["capo_lightsail.types.bucket.Bucket"]
    """<p>An object that describes the bucket that is created.</p>"""
    operations: NotRequired["capo_lightsail.types.operation_list.OperationList"]
    """<p>An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateBucketResult:
    out: CreateBucketResult = {}  # type: ignore[typeddict-item]
    if data.get("bucket") is not None:
        import capo_lightsail.types.bucket

        out["bucket"] = capo_lightsail.types.bucket._deserialize_aws_json_1_1(
            data["bucket"]
        )
    if data.get("operations") is not None:
        import capo_lightsail.types.operation_list

        out["operations"] = (
            capo_lightsail.types.operation_list._deserialize_aws_json_1_1(
                data["operations"]
            )
        )
    return out
