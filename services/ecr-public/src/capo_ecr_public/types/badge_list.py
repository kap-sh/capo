"""Generated from Smithy shape ``com.amazonaws.ecrpublic#BadgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_badge

BadgeList: TypeAlias = list["capo_ecr_public.types.repository_badge.RepositoryBadge"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BadgeList) -> list:
    import capo_ecr_public.types.repository_badge

    out: list = []
    for item in value:
        out.append(capo_ecr_public.types.repository_badge.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> BadgeList:
    import capo_ecr_public.types.repository_badge

    out: BadgeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.repository_badge.deserialize_aws_json_1_1(item)
        )
    return out
