"""Generated from Smithy shape ``com.amazonaws.ecr#RepositoryCreationTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.repository_creation_template

RepositoryCreationTemplateList: TypeAlias = list[
    "capo_ecr.types.repository_creation_template.RepositoryCreationTemplate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryCreationTemplateList:
    import capo_ecr.types.repository_creation_template

    out: RepositoryCreationTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.repository_creation_template._deserialize_aws_json_1_1(item)
        )
    return out
