"""Generated from Smithy shape ``com.amazonaws.ecr#BatchCheckLayerAvailabilityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.batched_operation_layer_digest_list
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name


class BatchCheckLayerAvailabilityRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry that contains the image layers to check. If you do not specify a registry, the default registry is assumed.</p>"""
    repository_name: "capo_ecr.types.repository_name.RepositoryName"
    """<p>The name of the repository that is associated with the image layers to check.</p>"""
    layer_digests: "capo_ecr.types.batched_operation_layer_digest_list.BatchedOperationLayerDigestList"
    """<p>The digests of the image layers to check.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchCheckLayerAvailabilityRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr.types.batched_operation_layer_digest_list

    out["layerDigests"] = (
        capo_ecr.types.batched_operation_layer_digest_list._serialize_aws_json_1_1(
            value["layer_digests"]
        )
    )
    return out
