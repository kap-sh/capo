"""Generated from Smithy shape ``com.amazonaws.redshift#SystemRoleNameList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.system_role_name

SystemRoleNameList: TypeAlias = list[
    "capo_redshift.types.system_role_name.SystemRoleName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: SystemRoleNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.SystemRoleName.{n}", str(item)))


def _deserialize_query(el: Element) -> SystemRoleNameList:
    out: SystemRoleNameList = []
    for child in el.findall("SystemRoleName"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: SystemRoleNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> SystemRoleNameList:
    out: SystemRoleNameList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
