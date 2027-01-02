"""Generated from Smithy shape ``com.amazonaws.cloudfront#KGKeyPairIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.kg_key_pair_ids

KGKeyPairIdsList: TypeAlias = list["capo_cloudfront.types.kg_key_pair_ids.KGKeyPairIds"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KGKeyPairIdsList:
    import capo_cloudfront.types.kg_key_pair_ids

    out: KGKeyPairIdsList = []
    for child in el.findall("KeyGroup"):
        out.append(capo_cloudfront.types.kg_key_pair_ids._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> KGKeyPairIdsList:
    import capo_cloudfront.types.kg_key_pair_ids

    out: KGKeyPairIdsList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.kg_key_pair_ids._deserialize_xml(child))
    return out
