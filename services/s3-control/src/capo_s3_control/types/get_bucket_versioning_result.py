"""Generated from Smithy shape ``com.amazonaws.s3control#GetBucketVersioningResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.bucket_versioning_status
    import capo_s3_control.types.mfa_delete_status


class GetBucketVersioningResult(TypedDict, closed=True):
    status: NotRequired[
        "capo_s3_control.types.bucket_versioning_status.BucketVersioningStatus"
    ]
    """<p>The versioning state of the S3 on Outposts bucket.</p>"""
    mfa_delete: NotRequired["capo_s3_control.types.mfa_delete_status.MFADeleteStatus"]
    """<p>Specifies whether MFA delete is enabled in the bucket versioning configuration. This element is returned only if the bucket has been configured with MFA delete. If MFA delete has never been configured for the bucket, this element is not returned.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketVersioningResult:
    out: GetBucketVersioningResult = {}  # type: ignore[typeddict-item]
    child_status = el.find("Status")
    if child_status is not None:
        import capo_s3_control.types.bucket_versioning_status

        out["status"] = capo_s3_control.types.bucket_versioning_status._deserialize_xml(
            child_status
        )
    child_mfa_delete = el.find("MfaDelete")
    if child_mfa_delete is not None:
        import capo_s3_control.types.mfa_delete_status

        out["mfa_delete"] = capo_s3_control.types.mfa_delete_status._deserialize_xml(
            child_mfa_delete
        )
    return out
