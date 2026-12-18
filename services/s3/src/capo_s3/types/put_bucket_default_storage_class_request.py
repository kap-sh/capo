"""Generated from Smithy shape ``com.amazonaws.s3#PutBucketDefaultStorageClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement
from capo_s3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.content_md5
    import capo_s3.types.default_storage_class_configuration


class PutBucketDefaultStorageClassRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p>The name of the general purpose bucket.</p>"""
    content_md5: NotRequired["capo_s3.types.content_md5.ContentMD5"]
    """<p>The MD5 hash of the <code>PutBucketDefaultStorageClass</code> request body.</p> <p>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically.</p>"""
    checksum_algorithm: NotRequired[
        "capo_s3.types.checksum_algorithm.ChecksumAlgorithm"
    ]
    """<p>Indicates the algorithm that you want Amazon S3 to use to create the checksum. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html"> Checking object integrity</a> in the <i>Amazon S3 User Guide</i>.</p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the general purpose bucket's owner.</p>"""
    default_storage_class_configuration: "capo_s3.types.default_storage_class_configuration.DefaultStorageClassConfiguration"
    """<p>The configuration that specifies the default storage class of the general purpose bucket.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: PutBucketDefaultStorageClassRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.default_storage_class_configuration

    capo_s3.types.default_storage_class_configuration.serialize_xml(
        value["default_storage_class_configuration"],
        el,
        "DefaultStorageClassConfiguration",
    )


def deserialize_xml(el: Element) -> PutBucketDefaultStorageClassRequest:
    out: PutBucketDefaultStorageClassRequest = {}  # type: ignore[typeddict-item]
    child_bucket = el.find("Bucket")
    if child_bucket is not None:
        out["bucket"] = str(child_bucket.text or "")
    else:
        out["bucket"] = ""
    child_default_storage_class_configuration = el.find(
        "DefaultStorageClassConfiguration"
    )
    if child_default_storage_class_configuration is not None:
        import capo_s3.types.default_storage_class_configuration

        out["default_storage_class_configuration"] = (
            capo_s3.types.default_storage_class_configuration.deserialize_xml(
                child_default_storage_class_configuration
            )
        )
    else:
        raise DeserializationError(
            "PutBucketDefaultStorageClassRequest.default_storage_class_configuration required"
        )
    return out
