"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CompleteLayerUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.layer_digest_list
    import capo_ecr_public.types.registry_id_or_alias
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type
    import capo_ecr_public.types.upload_id


class CompleteLayerUploadRequest(TypedDict, closed=True):
    registry_id: NotRequired[
        "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
    ]
    """<p>The Amazon Web Services account ID, or registry alias, associated with the registry where layers are uploaded. If you do not specify a registry, the default public registry is assumed.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository in a public registry to associate with the image layer.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""
    upload_id: "capo_ecr_public.types.upload_id.UploadId"
    """<p>The upload ID from a previous <code>InitiateLayerUpload</code> operation to associate with the image layer.</p>"""
    layer_digests: "capo_ecr_public.types.layer_digest_list.LayerDigestList"
    """<p>The <code>sha256</code> digest of the image layer.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CompleteLayerUploadRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    if "repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["repositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["repository_type"]
            )
        )
    out["uploadId"] = value["upload_id"]
    import capo_ecr_public.types.layer_digest_list

    out["layerDigests"] = (
        capo_ecr_public.types.layer_digest_list.serialize_aws_json_1_1(
            value["layer_digests"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> CompleteLayerUploadRequest:
    out: CompleteLayerUploadRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("uploadId") is not None:
        out["upload_id"] = data["uploadId"]
    else:
        out["upload_id"] = ""
    if data.get("layerDigests") is not None:
        import capo_ecr_public.types.layer_digest_list

        out["layer_digests"] = (
            capo_ecr_public.types.layer_digest_list.deserialize_aws_json_1_1(
                data["layerDigests"]
            )
        )
    else:
        out["layer_digests"] = []
    return out
