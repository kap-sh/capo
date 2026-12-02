"""Generated from Smithy shape ``com.amazonaws.ecrpublic#UploadLayerPartRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.layer_part_blob
    import capo_ecr_public.types.part_size
    import capo_ecr_public.types.registry_id_or_alias
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type
    import capo_ecr_public.types.upload_id


class UploadLayerPartRequest(TypedDict, closed=True):
    registry_id: NotRequired[
        "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
    ]
    """<p>The Amazon Web Services account ID, or registry alias, that's associated with the registry that you're uploading layer parts to. If you do not specify a registry, the default public registry is assumed.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository that you're uploading layer parts to.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""
    upload_id: "capo_ecr_public.types.upload_id.UploadId"
    """<p>The upload ID from a previous <code>InitiateLayerUpload</code> operation to associate with the layer part upload.</p>"""
    part_first_byte: "capo_ecr_public.types.part_size.PartSize"
    """<p>The position of the first byte of the layer part witin the overall image layer.</p>"""
    part_last_byte: "capo_ecr_public.types.part_size.PartSize"
    """<p>The position of the last byte of the layer part within the overall image layer.</p>"""
    layer_part_blob: "capo_ecr_public.types.layer_part_blob.LayerPartBlob"
    """<p>The base64-encoded layer part payload.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UploadLayerPartRequest) -> dict:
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
    out["partFirstByte"] = value["part_first_byte"]
    out["partLastByte"] = value["part_last_byte"]
    import capo_ecr_public.types.layer_part_blob

    out["layerPartBlob"] = capo_ecr_public.types.layer_part_blob.serialize_aws_json_1_1(
        value["layer_part_blob"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> UploadLayerPartRequest:
    out: UploadLayerPartRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("partFirstByte") is not None:
        out["part_first_byte"] = data["partFirstByte"]
    else:
        out["part_first_byte"] = 0
    if data.get("partLastByte") is not None:
        out["part_last_byte"] = data["partLastByte"]
    else:
        out["part_last_byte"] = 0
    if data.get("layerPartBlob") is not None:
        import capo_ecr_public.types.layer_part_blob

        out["layer_part_blob"] = (
            capo_ecr_public.types.layer_part_blob.deserialize_aws_json_1_1(
                data["layerPartBlob"]
            )
        )
    else:
        out["layer_part_blob"] = b""
    return out
