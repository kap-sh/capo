"""Generated from Smithy shape ``com.amazonaws.iam#CertificationMapType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.certification_key_type
    import capo_iam.types.certification_value_type

CertificationMapType: TypeAlias = dict[
    "capo_iam.types.certification_key_type.CertificationKeyType",
    "capo_iam.types.certification_value_type.CertificationValueType",
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CertificationMapType:
    out: CertificationMapType = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CertificationMapType:
    out: CertificationMapType = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out
