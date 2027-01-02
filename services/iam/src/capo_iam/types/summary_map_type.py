"""Generated from Smithy shape ``com.amazonaws.iam#summaryMapType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.summary_key_type
    import capo_iam.types.summary_value_type

summaryMapType: TypeAlias = dict[
    "capo_iam.types.summary_key_type.summaryKeyType",
    "capo_iam.types.summary_value_type.summaryValueType",
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> summaryMapType:
    out: summaryMapType = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        import capo_iam.types.summary_key_type

        key = capo_iam.types.summary_key_type._deserialize_query(key_element)
        value = int(str(value_element.text))
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> summaryMapType:
    out: summaryMapType = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        import capo_iam.types.summary_key_type

        key = capo_iam.types.summary_key_type._deserialize_query(key_element)
        value = int(str(value_element.text))
        out[key] = value
    return out
