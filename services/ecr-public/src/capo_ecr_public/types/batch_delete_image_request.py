"""Generated from Smithy shape ``com.amazonaws.ecrpublic#BatchDeleteImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_identifier_list
    import capo_ecr_public.types.registry_id_or_alias
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class BatchDeleteImageRequest(TypedDict, closed=True):
    registry_id: NotRequired[
        "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
    ]
    """<p>The Amazon Web Services account ID, or registry alias, that's associated with the registry that contains the image to delete. If you do not specify a registry, the default public registry is assumed.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The repository in a public registry that contains the image to delete.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""
    image_ids: "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
    """<p>A list of image ID references that correspond to images to delete. The format of the <code>imageIds</code> reference is <code>imageTag=tag</code> or <code>imageDigest=digest</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchDeleteImageRequest) -> dict:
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
    import capo_ecr_public.types.image_identifier_list

    out["imageIds"] = (
        capo_ecr_public.types.image_identifier_list.serialize_aws_json_1_1(
            value["image_ids"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchDeleteImageRequest:
    out: BatchDeleteImageRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("imageIds") is not None:
        import capo_ecr_public.types.image_identifier_list

        out["image_ids"] = (
            capo_ecr_public.types.image_identifier_list.deserialize_aws_json_1_1(
                data["imageIds"]
            )
        )
    else:
        out["image_ids"] = []
    return out
