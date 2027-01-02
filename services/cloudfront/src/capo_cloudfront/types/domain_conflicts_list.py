"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainConflictsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.domain_conflict

DomainConflictsList: TypeAlias = list[
    "capo_cloudfront.types.domain_conflict.DomainConflict"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DomainConflictsList:
    import capo_cloudfront.types.domain_conflict

    out: DomainConflictsList = []
    for child in el.findall("DomainConflicts"):
        out.append(capo_cloudfront.types.domain_conflict._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DomainConflictsList:
    import capo_cloudfront.types.domain_conflict

    out: DomainConflictsList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.domain_conflict._deserialize_xml(child))
    return out
