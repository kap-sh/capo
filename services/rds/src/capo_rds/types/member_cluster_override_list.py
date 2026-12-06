"""Generated from Smithy shape ``com.amazonaws.rds#MemberClusterOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.member_cluster_override

MemberClusterOverrideList: TypeAlias = list[
    "capo_rds.types.member_cluster_override.MemberClusterOverride"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: MemberClusterOverrideList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.member_cluster_override

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.member_cluster_override.serialize_query(
            item, pairs, f"{prefix}.MemberClusterOverride.{n}"
        )


def deserialize_query(el: Element) -> MemberClusterOverrideList:
    import capo_rds.types.member_cluster_override

    out: MemberClusterOverrideList = []
    for child in el.findall("MemberClusterOverride"):
        out.append(capo_rds.types.member_cluster_override.deserialize_query(child))
    return out


def serialize_query_flat(
    value: MemberClusterOverrideList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.member_cluster_override

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.member_cluster_override.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(parent: Element, tag: str) -> MemberClusterOverrideList:
    import capo_rds.types.member_cluster_override

    out: MemberClusterOverrideList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.member_cluster_override.deserialize_query(child))
    return out
