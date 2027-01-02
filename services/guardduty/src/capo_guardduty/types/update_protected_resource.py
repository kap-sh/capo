"""Generated from Smithy shape ``com.amazonaws.guardduty#UpdateProtectedResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.update_s3_bucket_resource


class UpdateProtectedResource(TypedDict, closed=True):
    s3_bucket: NotRequired[
        "capo_guardduty.types.update_s3_bucket_resource.UpdateS3BucketResource"
    ]
    """<p>Information about the protected S3 bucket resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProtectedResource) -> dict:
    out: dict = {}
    if "s3_bucket" in value:
        import capo_guardduty.types.update_s3_bucket_resource

        out["s3Bucket"] = (
            capo_guardduty.types.update_s3_bucket_resource._serialize_json(
                value["s3_bucket"]
            )
        )
    return out
