"""Generated from Smithy shape ``com.amazonaws.iam#rolePermissionRestrictionArnListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type

rolePermissionRestrictionArnListType: TypeAlias = list[
    "capo_iam.types.arn_type.arnType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> rolePermissionRestrictionArnListType:
    out: rolePermissionRestrictionArnListType = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> rolePermissionRestrictionArnListType:
    out: rolePermissionRestrictionArnListType = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
