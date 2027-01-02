"""Generated from Smithy shape ``com.amazonaws.s3#VersioningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.bucket_versioning_status
    import capo_s3.types.mfa_delete


class VersioningConfiguration(TypedDict, closed=True):
    mfa_delete: NotRequired["capo_s3.types.mfa_delete.MFADelete"]
    """<p>Specifies whether MFA delete is enabled in the bucket versioning configuration. This element is only returned if the bucket has been configured with MFA delete. If the bucket has never been so configured, this element is not returned.</p>"""
    status: NotRequired["capo_s3.types.bucket_versioning_status.BucketVersioningStatus"]
    """<p>The versioning state of the bucket.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: VersioningConfiguration, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "mfa_delete" in value:
        import capo_s3.types.mfa_delete

        capo_s3.types.mfa_delete._serialize_xml(value["mfa_delete"], el, "MfaDelete")
    if "status" in value:
        import capo_s3.types.bucket_versioning_status

        capo_s3.types.bucket_versioning_status._serialize_xml(
            value["status"], el, "Status"
        )
