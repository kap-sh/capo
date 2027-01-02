"""Generated from Smithy shape ``com.amazonaws.rds#MemberClusterOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.member_cluster_override

MemberClusterOverrideList: TypeAlias = list[
    "capo_rds.types.member_cluster_override.MemberClusterOverride"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: MemberClusterOverrideList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.member_cluster_override

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.member_cluster_override._serialize_query(
            item, pairs, f"{prefix}.MemberClusterOverride.{n}"
        )


def _serialize_query_flat(
    value: MemberClusterOverrideList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.member_cluster_override

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.member_cluster_override._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
