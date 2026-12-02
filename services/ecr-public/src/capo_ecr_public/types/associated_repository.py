"""Generated from Smithy shape ``com.amazonaws.ecrpublic#AssociatedRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class AssociatedRepository(TypedDict, closed=True):
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the associated repository.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the associated repository.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociatedRepository) -> dict:
    out: dict = {}
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["repositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["repository_type"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociatedRepository:
    out: AssociatedRepository = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    return out
