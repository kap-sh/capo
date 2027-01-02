"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SetImageStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.image_status
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type
    import capo_ecr_public.types.timestamp


class SetImageStatusResponse(TypedDict, closed=True):
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The repository name that's associated with the request.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository.</p>"""
    image_id: NotRequired["capo_ecr_public.types.image_identifier.ImageIdentifier"]
    """<p>The image ID of the image that the status was set on.</p>"""
    status: NotRequired["capo_ecr_public.types.image_status.ImageStatus"]
    """<p>The status of the image. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code>: The image isn't scheduled for deletion.</p> </li> <li> <p> <code>DEPRECATED</code>: The image is scheduled for deletion. Entitled buyers can still pull it until it's deleted.</p> </li> </ul>"""
    scheduled_deletion_at: NotRequired["capo_ecr_public.types.timestamp.Timestamp"]
    """<p>The date and time that the deprecated image is scheduled for deletion. This is the time of the <code>SetImageStatus</code> request plus the deprecation period. Amazon ECR deletes the image within 24 hours after this time. Amazon ECR returns this value only when the image status is <code>DEPRECATED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetImageStatusResponse:
    out: SetImageStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type._deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier._deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    if data.get("status") is not None:
        import capo_ecr_public.types.image_status

        out["status"] = capo_ecr_public.types.image_status._deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("scheduledDeletionAt") is not None:
        import capo_ecr_public.types.timestamp

        out["scheduled_deletion_at"] = (
            capo_ecr_public.types.timestamp._deserialize_aws_json_1_1(
                data["scheduledDeletionAt"]
            )
        )
    return out
