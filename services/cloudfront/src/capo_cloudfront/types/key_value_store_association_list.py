"""Generated from Smithy shape ``com.amazonaws.cloudfront#KeyValueStoreAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.key_value_store_association

KeyValueStoreAssociationList: TypeAlias = list[
    "capo_cloudfront.types.key_value_store_association.KeyValueStoreAssociation"
]


# --- restXml ser/de ---
def _serialize_xml(
    value: KeyValueStoreAssociationList, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_cloudfront.types.key_value_store_association

        capo_cloudfront.types.key_value_store_association._serialize_xml(
            item, el, "KeyValueStoreAssociation"
        )


def _deserialize_xml(el: Element) -> KeyValueStoreAssociationList:
    import capo_cloudfront.types.key_value_store_association

    out: KeyValueStoreAssociationList = []
    for child in el.findall("KeyValueStoreAssociation"):
        out.append(
            capo_cloudfront.types.key_value_store_association._deserialize_xml(child)
        )
    return out


def _serialize_xml_flat(
    value: KeyValueStoreAssociationList, parent: Element, tag: str
) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_cloudfront.types.key_value_store_association

        capo_cloudfront.types.key_value_store_association._serialize_xml(
            item, parent, tag
        )


def _deserialize_xml_flat(parent: Element, tag: str) -> KeyValueStoreAssociationList:
    import capo_cloudfront.types.key_value_store_association

    out: KeyValueStoreAssociationList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.key_value_store_association._deserialize_xml(child)
        )
    return out
