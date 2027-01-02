"""Generated from Smithy shape ``com.amazonaws.ecr#UpdateImageStorageClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_identifier
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name
    import capo_ecr.types.target_storage_class


class UpdateImageStorageClassRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry that contains the image to transition. If you do not specify a registry, the default registry is assumed.</p>"""
    repository_name: "capo_ecr.types.repository_name.RepositoryName"
    """<p>The name of the repository that contains the image to transition.</p>"""
    image_id: "capo_ecr.types.image_identifier.ImageIdentifier"
    target_storage_class: "capo_ecr.types.target_storage_class.TargetStorageClass"
    """<p>The target storage class for the image.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateImageStorageClassRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr.types.image_identifier

    out["imageId"] = capo_ecr.types.image_identifier._serialize_aws_json_1_1(
        value["image_id"]
    )
    import capo_ecr.types.target_storage_class

    out["targetStorageClass"] = (
        capo_ecr.types.target_storage_class._serialize_aws_json_1_1(
            value["target_storage_class"]
        )
    )
    return out
