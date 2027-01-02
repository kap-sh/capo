"""Generated from Smithy shape ``com.amazonaws.elasticache#UserGroupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.user_group_id

UserGroupIdList: TypeAlias = list["capo_elasticache.types.user_group_id.UserGroupId"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: UserGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> UserGroupIdList:
    out: UserGroupIdList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: UserGroupIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> UserGroupIdList:
    out: UserGroupIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
