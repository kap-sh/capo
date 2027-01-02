"""Generated from Smithy shape ``com.amazonaws.ecr#CompleteLayerUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.layer_digest_list
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name
    import capo_ecr.types.upload_id


class CompleteLayerUploadRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry to which to upload layers. If you do not specify a registry, the default registry is assumed.</p>"""
    repository_name: "capo_ecr.types.repository_name.RepositoryName"
    """<p>The name of the repository to associate with the image layer.</p>"""
    upload_id: "capo_ecr.types.upload_id.UploadId"
    """<p>The upload ID from a previous <a>InitiateLayerUpload</a> operation to associate with the image layer.</p>"""
    layer_digests: "capo_ecr.types.layer_digest_list.LayerDigestList"
    """<p>The <code>sha256</code> digest of the image layer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompleteLayerUploadRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    out["uploadId"] = value["upload_id"]
    import capo_ecr.types.layer_digest_list

    out["layerDigests"] = capo_ecr.types.layer_digest_list._serialize_aws_json_1_1(
        value["layer_digests"]
    )
    return out
