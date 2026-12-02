"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PremiumRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.premium_repository

PremiumRepositoryList: TypeAlias = list[
    "capo_ecr_public.types.premium_repository.PremiumRepository"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PremiumRepositoryList) -> list:
    import capo_ecr_public.types.premium_repository

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.premium_repository.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> PremiumRepositoryList:
    import capo_ecr_public.types.premium_repository

    out: PremiumRepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.premium_repository.deserialize_aws_json_1_1(item)
        )
    return out
