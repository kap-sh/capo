"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConflictingAliases``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.conflicting_alias

ConflictingAliases: TypeAlias = list[
    "capo_cloudfront.types.conflicting_alias.ConflictingAlias"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ConflictingAliases:
    import capo_cloudfront.types.conflicting_alias

    out: ConflictingAliases = []
    for child in el.findall("ConflictingAlias"):
        out.append(capo_cloudfront.types.conflicting_alias._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ConflictingAliases:
    import capo_cloudfront.types.conflicting_alias

    out: ConflictingAliases = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.conflicting_alias._deserialize_xml(child))
    return out
