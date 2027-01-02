"""Generated from Smithy shape ``com.amazonaws.ecrpublic#BadgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_badge

BadgeList: TypeAlias = list["capo_ecr_public.types.repository_badge.RepositoryBadge"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BadgeList:
    import capo_ecr_public.types.repository_badge

    out: BadgeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.repository_badge._deserialize_aws_json_1_1(item)
        )
    return out
