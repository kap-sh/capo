"""Generated from Smithy shape ``com.amazonaws.ecrpublic#AssociatedRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.associated_repository

AssociatedRepositoryList: TypeAlias = list[
    "capo_ecr_public.types.associated_repository.AssociatedRepository"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociatedRepositoryList) -> list:
    import capo_ecr_public.types.associated_repository

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.associated_repository.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AssociatedRepositoryList:
    import capo_ecr_public.types.associated_repository

    out: AssociatedRepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.associated_repository.deserialize_aws_json_1_1(item)
        )
    return out
