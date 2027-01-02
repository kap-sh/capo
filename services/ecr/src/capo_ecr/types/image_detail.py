"""Generated from Smithy shape ``com.amazonaws.ecr#ImageDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_digest
    import capo_ecr.types.image_scan_findings_summary
    import capo_ecr.types.image_scan_status
    import capo_ecr.types.image_size_in_bytes
    import capo_ecr.types.image_status
    import capo_ecr.types.image_tag_list
    import capo_ecr.types.last_activated_at_timestamp
    import capo_ecr.types.last_archived_at_timestamp
    import capo_ecr.types.media_type
    import capo_ecr.types.push_timestamp
    import capo_ecr.types.recorded_pull_timestamp
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name


class ImageDetail(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry to which this image belongs.</p>"""
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The name of the repository to which this image belongs.</p>"""
    image_digest: NotRequired["capo_ecr.types.image_digest.ImageDigest"]
    """<p>The <code>sha256</code> digest of the image manifest.</p>"""
    image_tags: NotRequired["capo_ecr.types.image_tag_list.ImageTagList"]
    """<p>The list of tags associated with this image.</p>"""
    image_size_in_bytes: NotRequired[
        "capo_ecr.types.image_size_in_bytes.ImageSizeInBytes"
    ]
    """<p>The size, in bytes, of the image in the repository.</p> <p>If the image is a manifest list, this will be the max size of all manifests in the list.</p> <note> <p>Starting with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the <code>docker images</code> command shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console.</p> </note>"""
    image_pushed_at: NotRequired["capo_ecr.types.push_timestamp.PushTimestamp"]
    """<p>The date and time, expressed in standard JavaScript date format, at which the current image was pushed to the repository. </p>"""
    image_scan_status: NotRequired["capo_ecr.types.image_scan_status.ImageScanStatus"]
    """<p>The current state of the scan.</p>"""
    image_scan_findings_summary: NotRequired[
        "capo_ecr.types.image_scan_findings_summary.ImageScanFindingsSummary"
    ]
    """<p>A summary of the last completed image scan.</p>"""
    image_manifest_media_type: NotRequired["capo_ecr.types.media_type.MediaType"]
    """<p>The media type of the image manifest.</p>"""
    artifact_media_type: NotRequired["capo_ecr.types.media_type.MediaType"]
    """<p>The artifact media type of the image.</p>"""
    last_recorded_pull_time: NotRequired[
        "capo_ecr.types.recorded_pull_timestamp.RecordedPullTimestamp"
    ]
    """<p>The date and time, expressed in standard JavaScript date format, when Amazon ECR recorded the last image pull.</p> <note> <p>Amazon ECR refreshes the last image pull timestamp at least once every 24 hours. For example, if you pull an image once a day then the <code>lastRecordedPullTime</code> timestamp will indicate the exact time that the image was last pulled. However, if you pull an image once an hour, because Amazon ECR refreshes the <code>lastRecordedPullTime</code> timestamp at least once every 24 hours, the result may not be the exact time that the image was last pulled.</p> </note>"""
    subject_manifest_digest: NotRequired["capo_ecr.types.image_digest.ImageDigest"]
    """<p>The digest of the subject manifest for images that are referrers.</p>"""
    image_status: NotRequired["capo_ecr.types.image_status.ImageStatus"]
    """<p>The current status of the image.</p>"""
    last_archived_at: NotRequired[
        "capo_ecr.types.last_archived_at_timestamp.LastArchivedAtTimestamp"
    ]
    """<p>The date and time, expressed in standard JavaScript date format, when the image was last transitioned to Amazon ECR archive.</p>"""
    last_activated_at: NotRequired[
        "capo_ecr.types.last_activated_at_timestamp.LastActivatedAtTimestamp"
    ]
    """<p>The date and time, expressed in standard JavaScript date format, when the image was last restored from Amazon ECR archive to Amazon ECR standard.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageDetail:
    out: ImageDetail = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("imageDigest") is not None:
        out["image_digest"] = data["imageDigest"]
    if data.get("imageTags") is not None:
        import capo_ecr.types.image_tag_list

        out["image_tags"] = capo_ecr.types.image_tag_list._deserialize_aws_json_1_1(
            data["imageTags"]
        )
    if data.get("imageSizeInBytes") is not None:
        out["image_size_in_bytes"] = data["imageSizeInBytes"]
    if data.get("imagePushedAt") is not None:
        import capo_ecr.types.push_timestamp

        out["image_pushed_at"] = (
            capo_ecr.types.push_timestamp._deserialize_aws_json_1_1(
                data["imagePushedAt"]
            )
        )
    if data.get("imageScanStatus") is not None:
        import capo_ecr.types.image_scan_status

        out["image_scan_status"] = (
            capo_ecr.types.image_scan_status._deserialize_aws_json_1_1(
                data["imageScanStatus"]
            )
        )
    if data.get("imageScanFindingsSummary") is not None:
        import capo_ecr.types.image_scan_findings_summary

        out["image_scan_findings_summary"] = (
            capo_ecr.types.image_scan_findings_summary._deserialize_aws_json_1_1(
                data["imageScanFindingsSummary"]
            )
        )
    if data.get("imageManifestMediaType") is not None:
        out["image_manifest_media_type"] = data["imageManifestMediaType"]
    if data.get("artifactMediaType") is not None:
        out["artifact_media_type"] = data["artifactMediaType"]
    if data.get("lastRecordedPullTime") is not None:
        import capo_ecr.types.recorded_pull_timestamp

        out["last_recorded_pull_time"] = (
            capo_ecr.types.recorded_pull_timestamp._deserialize_aws_json_1_1(
                data["lastRecordedPullTime"]
            )
        )
    if data.get("subjectManifestDigest") is not None:
        out["subject_manifest_digest"] = data["subjectManifestDigest"]
    if data.get("imageStatus") is not None:
        import capo_ecr.types.image_status

        out["image_status"] = capo_ecr.types.image_status._deserialize_aws_json_1_1(
            data["imageStatus"]
        )
    if data.get("lastArchivedAt") is not None:
        import capo_ecr.types.last_archived_at_timestamp

        out["last_archived_at"] = (
            capo_ecr.types.last_archived_at_timestamp._deserialize_aws_json_1_1(
                data["lastArchivedAt"]
            )
        )
    if data.get("lastActivatedAt") is not None:
        import capo_ecr.types.last_activated_at_timestamp

        out["last_activated_at"] = (
            capo_ecr.types.last_activated_at_timestamp._deserialize_aws_json_1_1(
                data["lastActivatedAt"]
            )
        )
    return out
