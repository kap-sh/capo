"""Generated from Smithy shape ``com.amazonaws.s3#CreateBucketMetadataConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement
from capo_s3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.content_md5
    import capo_s3.types.metadata_configuration


class CreateBucketMetadataConfigurationRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p> The general purpose bucket that you want to create the metadata configuration for. </p>"""
    content_md5: NotRequired["capo_s3.types.content_md5.ContentMD5"]
    """<p> The <code>Content-MD5</code> header for the metadata configuration. </p>"""
    checksum_algorithm: NotRequired[
        "capo_s3.types.checksum_algorithm.ChecksumAlgorithm"
    ]
    """<p> The checksum algorithm to use with your metadata configuration. </p>"""
    metadata_configuration: "capo_s3.types.metadata_configuration.MetadataConfiguration"
    """<p> The contents of your metadata configuration. </p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p> The expected owner of the general purpose bucket that corresponds to your metadata configuration. </p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: CreateBucketMetadataConfigurationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.metadata_configuration

    capo_s3.types.metadata_configuration.serialize_xml(
        value["metadata_configuration"], el, "MetadataConfiguration"
    )


def deserialize_xml(el: Element) -> CreateBucketMetadataConfigurationRequest:
    out: CreateBucketMetadataConfigurationRequest = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    else:
        out["bucket"] = ""
    child_metadata_configuration = el.find("MetadataConfiguration")
    if child_metadata_configuration is not None:
        import capo_s3.types.metadata_configuration

        out["metadata_configuration"] = (
            capo_s3.types.metadata_configuration.deserialize_xml(
                child_metadata_configuration
            )
        )
    else:
        raise DeserializationError(
            "CreateBucketMetadataConfigurationRequest.metadata_configuration required"
        )
    return out
