"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ReferencedImageDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_digest
    import capo_ecr_public.types.image_size_in_bytes
    import capo_ecr_public.types.image_status
    import capo_ecr_public.types.media_type
    import capo_ecr_public.types.push_timestamp
    import capo_ecr_public.types.timestamp


class ReferencedImageDetail(TypedDict, closed=True):
    image_digest: NotRequired["capo_ecr_public.types.image_digest.ImageDigest"]
    """<p>The <code>sha256</code> digest of the image manifest.</p>"""
    image_size_in_bytes: NotRequired[
        "capo_ecr_public.types.image_size_in_bytes.ImageSizeInBytes"
    ]
    """<p>The size, in bytes, of the image in the repository.</p> <p>If the image is a manifest list, this is the max size of all manifests in the list.</p> <note> <p>Beginning with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the <code>docker images</code> command shows the uncompressed image size, so it might return a larger image size than the image sizes that are returned by <code>DescribeImages</code>.</p> </note>"""
    image_pushed_at: NotRequired["capo_ecr_public.types.push_timestamp.PushTimestamp"]
    """<p>The date and time, expressed in standard JavaScript date format, which the current image tag was pushed to the repository at.</p>"""
    image_manifest_media_type: NotRequired["capo_ecr_public.types.media_type.MediaType"]
    """<p>The media type of the image manifest.</p>"""
    artifact_media_type: NotRequired["capo_ecr_public.types.media_type.MediaType"]
    """<p>The artifact media type of the image.</p>"""
    image_status: NotRequired["capo_ecr_public.types.image_status.ImageStatus"]
    """<p>The status of the image. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code>: The image isn't scheduled for deletion.</p> </li> <li> <p> <code>DEPRECATED</code>: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted.</p> </li> </ul>"""
    scheduled_deletion_at: NotRequired["capo_ecr_public.types.timestamp.Timestamp"]
    """<p>The date and time that the deprecated image is scheduled for deletion. This is the time of the <code>SetImageStatus</code> request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is <code>DEPRECATED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ReferencedImageDetail) -> dict:
    out: dict = {}
    if "image_digest" in value:
        out["imageDigest"] = value["image_digest"]
    if "image_size_in_bytes" in value:
        out["imageSizeInBytes"] = value["image_size_in_bytes"]
    if "image_pushed_at" in value:
        import capo_ecr_public.types.push_timestamp

        out["imagePushedAt"] = (
            capo_ecr_public.types.push_timestamp.serialize_aws_json_1_1(
                value["image_pushed_at"]
            )
        )
    if "image_manifest_media_type" in value:
        out["imageManifestMediaType"] = value["image_manifest_media_type"]
    if "artifact_media_type" in value:
        out["artifactMediaType"] = value["artifact_media_type"]
    if "image_status" in value:
        import capo_ecr_public.types.image_status

        out["imageStatus"] = capo_ecr_public.types.image_status.serialize_aws_json_1_1(
            value["image_status"]
        )
    if "scheduled_deletion_at" in value:
        import capo_ecr_public.types.timestamp

        out["scheduledDeletionAt"] = (
            capo_ecr_public.types.timestamp.serialize_aws_json_1_1(
                value["scheduled_deletion_at"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ReferencedImageDetail:
    out: ReferencedImageDetail = {}  # type: ignore[typeddict-item]
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("imageSizeInBytes") is not None:
        out["image_size_in_bytes"] = data["imageSizeInBytes"]
    if data.get("imagePushedAt") is not None:
        import capo_ecr_public.types.push_timestamp

        out["image_pushed_at"] = (
            capo_ecr_public.types.push_timestamp.deserialize_aws_json_1_1(
                data["imagePushedAt"]
            )
        )
    if data.get("imageManifestMediaType") is not None:
        out["image_manifest_media_type"] = data["imageManifestMediaType"]
    if data.get("artifactMediaType") is not None:
        out["artifact_media_type"] = data["artifactMediaType"]
    if data.get("imageStatus") is not None:
        import capo_ecr_public.types.image_status

        out["image_status"] = (
            capo_ecr_public.types.image_status.deserialize_aws_json_1_1(
                data["imageStatus"]
            )
        )
    if data.get("scheduledDeletionAt") is not None:
        import capo_ecr_public.types.timestamp

        out["scheduled_deletion_at"] = (
            capo_ecr_public.types.timestamp.deserialize_aws_json_1_1(
                data["scheduledDeletionAt"]
            )
        )
    return out
