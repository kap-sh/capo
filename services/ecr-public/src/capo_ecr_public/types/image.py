"""Generated from Smithy shape ``com.amazonaws.ecrpublic#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_digest
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.image_manifest
    import capo_ecr_public.types.media_type
    import capo_ecr_public.types.registry_id_or_alias
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class Image(TypedDict, closed=True):
    registry_id: NotRequired[
        "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
    ]
    """<p>The Amazon Web Services account ID that's associated with the registry containing the image.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the repository that's associated with the image.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository.</p>"""
    image_id: NotRequired["capo_ecr_public.types.image_identifier.ImageIdentifier"]
    """<p>An object that contains the image tag and image digest associated with an image.</p>"""
    image_manifest: NotRequired["capo_ecr_public.types.image_manifest.ImageManifest"]
    """<p>The image manifest that's associated with the image.</p>"""
    image_manifest_media_type: NotRequired["capo_ecr_public.types.media_type.MediaType"]
    """<p>The manifest media type of the image.</p>"""
    subject_manifest_digest: NotRequired[
        "capo_ecr_public.types.image_digest.ImageDigest"
    ]
    """<p>The digest of the manifest that this image refers to as its subject.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Image) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["repositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["repository_type"]
            )
        )
    if "image_id" in value:
        import capo_ecr_public.types.image_identifier

        out["imageId"] = capo_ecr_public.types.image_identifier.serialize_aws_json_1_1(
            value["image_id"]
        )
    if "image_manifest" in value:
        out["imageManifest"] = value["image_manifest"]
    if "image_manifest_media_type" in value:
        out["imageManifestMediaType"] = value["image_manifest_media_type"]
    if "subject_manifest_digest" in value:
        out["subjectManifestDigest"] = value["subject_manifest_digest"]
    return out


def deserialize_aws_json_1_1(data: dict) -> Image:
    out: Image = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier.deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    if data.get("imageManifest") is not None:
        out["image_manifest"] = data["imageManifest"]
    if data.get("imageManifestMediaType") is not None:
        out["image_manifest_media_type"] = data["imageManifestMediaType"]
    if data.get("subjectManifestDigest") is not None:
        out["subject_manifest_digest"] = data["subjectManifestDigest"]
    return out
