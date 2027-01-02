"""Generated from Smithy shape ``com.amazonaws.ec2#AssociatedRole``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.resource_arn
    import capo_ec2.types.string


class AssociatedRole(TypedDict, closed=True):
    associated_role_arn: NotRequired["capo_ec2.types.resource_arn.ResourceArn"]
    """<p>The ARN of the associated IAM role.</p>"""
    certificate_s3_bucket_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the Amazon S3 bucket in which the Amazon S3 object is stored.</p>"""
    certificate_s3_object_key: NotRequired["capo_ec2.types.string.String"]
    """<p>The key of the Amazon S3 object where the certificate, certificate chain, and encrypted private key bundle are stored. The object key is formatted as follows: <code>role_arn</code>/<code>certificate_arn</code>. </p>"""
    encryption_kms_key_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the KMS key used to encrypt the private key.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociatedRole:
    out: AssociatedRole = {}  # type: ignore[typeddict-item]
    child_associated_role_arn = el.find("associatedRoleArn")
    if child_associated_role_arn is not None:
        out["associated_role_arn"] = str(child_associated_role_arn.text or "")
    child_certificate_s3_bucket_name = el.find("certificateS3BucketName")
    if child_certificate_s3_bucket_name is not None:
        out["certificate_s3_bucket_name"] = str(
            child_certificate_s3_bucket_name.text or ""
        )
    child_certificate_s3_object_key = el.find("certificateS3ObjectKey")
    if child_certificate_s3_object_key is not None:
        out["certificate_s3_object_key"] = str(
            child_certificate_s3_object_key.text or ""
        )
    child_encryption_kms_key_id = el.find("encryptionKmsKeyId")
    if child_encryption_kms_key_id is not None:
        out["encryption_kms_key_id"] = str(child_encryption_kms_key_id.text or "")
    return out
