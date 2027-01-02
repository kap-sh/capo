"""Generated from Smithy shape ``com.amazonaws.guardduty#S3BucketDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.default_server_side_encryption
    import capo_guardduty.types.owner
    import capo_guardduty.types.public_access
    import capo_guardduty.types.s3_object_details
    import capo_guardduty.types.string
    import capo_guardduty.types.tags
    import capo_guardduty.types.timestamp


class S3BucketDetail(TypedDict, closed=True):
    arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket.</p>"""
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the S3 bucket.</p>"""
    type: NotRequired["capo_guardduty.types.string.String"]
    """<p>Describes whether the bucket is a source or destination bucket.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The date and time the bucket was created at.</p>"""
    owner: NotRequired["capo_guardduty.types.owner.Owner"]
    """<p>The owner of the S3 bucket.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>All tags attached to the S3 bucket</p>"""
    default_server_side_encryption: NotRequired[
        "capo_guardduty.types.default_server_side_encryption.DefaultServerSideEncryption"
    ]
    """<p>Describes the server side encryption method used in the S3 bucket.</p>"""
    public_access: NotRequired["capo_guardduty.types.public_access.PublicAccess"]
    """<p>Describes the public access policies that apply to the S3 bucket.</p>"""
    s3_object_details: NotRequired[
        "capo_guardduty.types.s3_object_details.S3ObjectDetails"
    ]
    """<p>Information about the S3 object that was scanned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3BucketDetail:
    out: S3BucketDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("owner") is not None:
        import capo_guardduty.types.owner

        out["owner"] = capo_guardduty.types.owner._deserialize_json(data["owner"])
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    if data.get("defaultServerSideEncryption") is not None:
        import capo_guardduty.types.default_server_side_encryption

        out["default_server_side_encryption"] = (
            capo_guardduty.types.default_server_side_encryption._deserialize_json(
                data["defaultServerSideEncryption"]
            )
        )
    if data.get("publicAccess") is not None:
        import capo_guardduty.types.public_access

        out["public_access"] = capo_guardduty.types.public_access._deserialize_json(
            data["publicAccess"]
        )
    if data.get("s3ObjectDetails") is not None:
        import capo_guardduty.types.s3_object_details

        out["s3_object_details"] = (
            capo_guardduty.types.s3_object_details._deserialize_json(
                data["s3ObjectDetails"]
            )
        )
    return out
