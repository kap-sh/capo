"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_category

CategoryList: TypeAlias = list[
    "capo_ecr_public.types.repository_category.RepositoryCategory"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CategoryList) -> list:
    import capo_ecr_public.types.repository_category

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.repository_category._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> CategoryList:
    import capo_ecr_public.types.repository_category

    out: CategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.repository_category._deserialize_aws_json_1_1(item)
        )
    return out
