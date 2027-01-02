"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ContainerImageDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arch
    import capo_ecr_public.types.author
    import capo_ecr_public.types.date
    import capo_ecr_public.types.image_digest
    import capo_ecr_public.types.image_tags_list
    import capo_ecr_public.types.platform
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name


class ContainerImageDetails(TypedDict, closed=True):
    architecture: NotRequired["capo_ecr_public.types.arch.Arch"]
    """<p>The architecture of the image.</p>"""
    author: NotRequired["capo_ecr_public.types.author.Author"]
    """<p>The image author.</p>"""
    image_hash: NotRequired["capo_ecr_public.types.image_digest.ImageDigest"]
    """<p>The digest of the image.</p>"""
    image_tags: NotRequired["capo_ecr_public.types.image_tags_list.ImageTagsList"]
    """<p>The image tags that are associated with the image.</p>"""
    platform: NotRequired["capo_ecr_public.types.platform.Platform"]
    """<p>The platform of the image.</p>"""
    pushed_at: NotRequired["capo_ecr_public.types.date.Date"]
    """<p>The date and time the image was pushed.</p>"""
    registry: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry that the image is in.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the repository that the image is in.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContainerImageDetails:
    out: ContainerImageDetails = {}  # type: ignore[typeddict-item]
    if data.get("architecture") is not None:
        out["architecture"] = data["architecture"]
    if data.get("author") is not None:
        out["author"] = data["author"]
    if data.get("imageHash") is not None:
        out["image_hash"] = data["imageHash"]
    if data.get("imageTags") is not None:
        import capo_ecr_public.types.image_tags_list

        out["image_tags"] = (
            capo_ecr_public.types.image_tags_list._deserialize_aws_json_1_1(
                data["imageTags"]
            )
        )
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    if data.get("pushedAt") is not None:
        import capo_ecr_public.types.date

        out["pushed_at"] = capo_ecr_public.types.date._deserialize_aws_json_1_1(
            data["pushedAt"]
        )
    if data.get("registry") is not None:
        out["registry"] = data["registry"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    return out
