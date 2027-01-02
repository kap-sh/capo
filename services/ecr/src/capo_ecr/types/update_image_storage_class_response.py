"""Generated from Smithy shape ``com.amazonaws.ecr#UpdateImageStorageClassResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_identifier
    import capo_ecr.types.image_status
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name


class UpdateImageStorageClassResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The repository name associated with the request.</p>"""
    image_id: NotRequired["capo_ecr.types.image_identifier.ImageIdentifier"]
    image_status: NotRequired["capo_ecr.types.image_status.ImageStatus"]
    """<p>The current status of the image after the call to UpdateImageStorageClass is complete. Valid values are <code>ACTIVE</code>, <code>ARCHIVED</code>, and <code>ACTIVATING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateImageStorageClassResponse:
    out: UpdateImageStorageClassResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("imageId") is not None:
        import capo_ecr.types.image_identifier

        out["image_id"] = capo_ecr.types.image_identifier._deserialize_aws_json_1_1(
            data["imageId"]
        )
    if data.get("imageStatus") is not None:
        import capo_ecr.types.image_status

        out["image_status"] = capo_ecr.types.image_status._deserialize_aws_json_1_1(
            data["imageStatus"]
        )
    return out
