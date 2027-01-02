"""Generated from Smithy shape ``com.amazonaws.medialive#FrameCaptureS3Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.s3_canned_acl


class FrameCaptureS3Settings(TypedDict, closed=True):
    canned_acl: NotRequired["capo_medialive.types.s3_canned_acl.S3CannedAcl"]
    """Specify the canned ACL to apply to each S3 request. Defaults to none."""


# --- restJson1 ser/de ---
def _serialize_json(value: FrameCaptureS3Settings) -> dict:
    out: dict = {}
    if "canned_acl" in value:
        import capo_medialive.types.s3_canned_acl

        out["cannedAcl"] = capo_medialive.types.s3_canned_acl._serialize_json(
            value["canned_acl"]
        )
    return out


def _deserialize_json(data: dict) -> FrameCaptureS3Settings:
    out: FrameCaptureS3Settings = {}  # type: ignore[typeddict-item]
    if data.get("cannedAcl") is not None:
        import capo_medialive.types.s3_canned_acl

        out["canned_acl"] = capo_medialive.types.s3_canned_acl._deserialize_json(
            data["cannedAcl"]
        )
    return out
