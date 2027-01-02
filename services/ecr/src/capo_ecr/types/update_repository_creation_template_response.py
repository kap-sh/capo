"""Generated from Smithy shape ``com.amazonaws.ecr#UpdateRepositoryCreationTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_creation_template


class UpdateRepositoryCreationTemplateResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    repository_creation_template: NotRequired[
        "capo_ecr.types.repository_creation_template.RepositoryCreationTemplate"
    ]
    """<p>The details of the repository creation template associated with the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRepositoryCreationTemplateResponse:
    out: UpdateRepositoryCreationTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryCreationTemplate") is not None:
        import capo_ecr.types.repository_creation_template

        out["repository_creation_template"] = (
            capo_ecr.types.repository_creation_template._deserialize_aws_json_1_1(
                data["repositoryCreationTemplate"]
            )
        )
    return out
