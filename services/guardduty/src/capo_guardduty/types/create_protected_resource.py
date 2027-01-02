"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateProtectedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.create_s3_bucket_resource


class CreateProtectedResource(TypedDict, closed=True):
    s3_bucket: NotRequired[
        "capo_guardduty.types.create_s3_bucket_resource.CreateS3BucketResource"
    ]
    """<p>Information about the protected S3 bucket resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProtectedResource) -> dict:
    out: dict = {}
    if "s3_bucket" in value:
        import capo_guardduty.types.create_s3_bucket_resource

        out["s3Bucket"] = (
            capo_guardduty.types.create_s3_bucket_resource._serialize_json(
                value["s3_bucket"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CreateProtectedResource:
    out: CreateProtectedResource = {}  # type: ignore[typeddict-item]
    if data.get("s3Bucket") is not None:
        import capo_guardduty.types.create_s3_bucket_resource

        out["s3_bucket"] = (
            capo_guardduty.types.create_s3_bucket_resource._deserialize_json(
                data["s3Bucket"]
            )
        )
    return out
