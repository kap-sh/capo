"""Generated from Smithy shape ``com.amazonaws.s3control#VersioningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.bucket_versioning_status
    import capo_s3_control.types.mfa_delete


class VersioningConfiguration(TypedDict, closed=True):
    mfa_delete: NotRequired["capo_s3_control.types.mfa_delete.MFADelete"]
    """<p>Specifies whether MFA delete is enabled or disabled in the bucket versioning configuration for the S3 on Outposts bucket.</p>"""
    status: NotRequired[
        "capo_s3_control.types.bucket_versioning_status.BucketVersioningStatus"
    ]
    """<p>Sets the versioning state of the S3 on Outposts bucket.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: VersioningConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "mfa_delete" in value:
        import capo_s3_control.types.mfa_delete

        capo_s3_control.types.mfa_delete._serialize_xml(
            value["mfa_delete"], el, "MfaDelete"
        )
    if "status" in value:
        import capo_s3_control.types.bucket_versioning_status

        capo_s3_control.types.bucket_versioning_status._serialize_xml(
            value["status"], el, "Status"
        )
