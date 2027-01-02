"""Generated from Smithy shape ``com.amazonaws.mediaconvert#S3DestinationAccessControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.s3_object_canned_acl


class S3DestinationAccessControl(TypedDict, closed=True):
    canned_acl: NotRequired[
        "capo_mediaconvert.types.s3_object_canned_acl.S3ObjectCannedAcl"
    ]
    """Choose an Amazon S3 canned ACL for MediaConvert to apply to this output."""


# --- restJson1 ser/de ---
def _serialize_json(value: S3DestinationAccessControl) -> dict:
    out: dict = {}
    if "canned_acl" in value:
        import capo_mediaconvert.types.s3_object_canned_acl

        out["cannedAcl"] = capo_mediaconvert.types.s3_object_canned_acl._serialize_json(
            value["canned_acl"]
        )
    return out


def _deserialize_json(data: dict) -> S3DestinationAccessControl:
    out: S3DestinationAccessControl = {}  # type: ignore[typeddict-item]
    if data.get("cannedAcl") is not None:
        import capo_mediaconvert.types.s3_object_canned_acl

        out["canned_acl"] = (
            capo_mediaconvert.types.s3_object_canned_acl._deserialize_json(
                data["cannedAcl"]
            )
        )
    return out
