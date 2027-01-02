"""Generated from Smithy shape ``com.amazonaws.ec2#AccessScopePathList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.access_scope_path

AccessScopePathList: TypeAlias = list[
    "capo_ec2.types.access_scope_path.AccessScopePath"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AccessScopePathList:
    import capo_ec2.types.access_scope_path

    out: AccessScopePathList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.access_scope_path._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AccessScopePathList:
    import capo_ec2.types.access_scope_path

    out: AccessScopePathList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.access_scope_path._deserialize_ec2_query(child))
    return out
