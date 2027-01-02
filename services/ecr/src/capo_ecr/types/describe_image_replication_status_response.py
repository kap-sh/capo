"""Generated from Smithy shape ``com.amazonaws.ecr#DescribeImageReplicationStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_identifier
    import capo_ecr.types.image_replication_status_list
    import capo_ecr.types.repository_name


class DescribeImageReplicationStatusResponse(TypedDict, closed=True):
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The repository name associated with the request.</p>"""
    image_id: NotRequired["capo_ecr.types.image_identifier.ImageIdentifier"]
    replication_statuses: NotRequired[
        "capo_ecr.types.image_replication_status_list.ImageReplicationStatusList"
    ]
    """<p>The replication status details for the images in the specified repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImageReplicationStatusResponse:
    out: DescribeImageReplicationStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("imageId") is not None:
        import capo_ecr.types.image_identifier

        out["image_id"] = capo_ecr.types.image_identifier._deserialize_aws_json_1_1(
            data["imageId"]
        )
    if data.get("replicationStatuses") is not None:
        import capo_ecr.types.image_replication_status_list

        out["replication_statuses"] = (
            capo_ecr.types.image_replication_status_list._deserialize_aws_json_1_1(
                data["replicationStatuses"]
            )
        )
    return out
