"""Generated from Smithy shape ``com.amazonaws.ec2#ExportToS3TaskSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.container_format
    import capo_ec2.types.disk_image_format
    import capo_ec2.types.string


class ExportToS3TaskSpecification(TypedDict, closed=True):
    disk_image_format: NotRequired["capo_ec2.types.disk_image_format.DiskImageFormat"]
    """<p>The format for the exported image.</p>"""
    container_format: NotRequired["capo_ec2.types.container_format.ContainerFormat"]
    """<p>The container format used to combine disk images with metadata (such as OVF). If absent, only the disk image is exported.</p>"""
    s3_bucket: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon S3 bucket for the destination image. The destination bucket must exist and have an access control list (ACL) attached that specifies the Region-specific canonical account ID for the <code>Grantee</code>. For more information about the ACL to your S3 bucket, see <a href="https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport.html#vmexport-prerequisites">Prerequisites</a> in the VM Import/Export User Guide.</p>"""
    s3_prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The image is written to a single object in the Amazon S3 bucket at the S3 key s3prefix + exportTaskId + '.' + diskImageFormat.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ExportToS3TaskSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "disk_image_format" in value:
        import capo_ec2.types.disk_image_format

        capo_ec2.types.disk_image_format._serialize_ec2_query(
            value["disk_image_format"], pairs, f"{key_prefix}DiskImageFormat"
        )
    if "container_format" in value:
        import capo_ec2.types.container_format

        capo_ec2.types.container_format._serialize_ec2_query(
            value["container_format"], pairs, f"{key_prefix}ContainerFormat"
        )
    if "s3_bucket" in value:
        pairs.append((f"{key_prefix}S3Bucket", str(value["s3_bucket"])))
    if "s3_prefix" in value:
        pairs.append((f"{key_prefix}S3Prefix", str(value["s3_prefix"])))
