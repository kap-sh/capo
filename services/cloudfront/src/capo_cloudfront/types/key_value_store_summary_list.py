"""Generated from Smithy shape ``com.amazonaws.cloudfront#KeyValueStoreSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.key_value_store

KeyValueStoreSummaryList: TypeAlias = list[
    "capo_cloudfront.types.key_value_store.KeyValueStore"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> KeyValueStoreSummaryList:
    import capo_cloudfront.types.key_value_store

    out: KeyValueStoreSummaryList = []
    for child in el.findall("KeyValueStore"):
        out.append(capo_cloudfront.types.key_value_store._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> KeyValueStoreSummaryList:
    import capo_cloudfront.types.key_value_store

    out: KeyValueStoreSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.key_value_store._deserialize_xml(child))
    return out
