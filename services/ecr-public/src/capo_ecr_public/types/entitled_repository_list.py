"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_repository

EntitledRepositoryList: TypeAlias = list[
    "capo_ecr_public.types.entitled_repository.EntitledRepository"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EntitledRepositoryList) -> list:
    import capo_ecr_public.types.entitled_repository

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.entitled_repository.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> EntitledRepositoryList:
    import capo_ecr_public.types.entitled_repository

    out: EntitledRepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.entitled_repository.deserialize_aws_json_1_1(item)
        )
    return out
