"""Generated from Smithy shape ``com.amazonaws.redshift#S3TableLastIngestionTimeMap``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string

S3TableLastIngestionTimeMap: TypeAlias = dict[
    "capo_redshift.types.string.String", "capo_redshift.types.string.String"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> S3TableLastIngestionTimeMap:
    out: S3TableLastIngestionTimeMap = {}
    for entry in el.findall("entry"):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> S3TableLastIngestionTimeMap:
    out: S3TableLastIngestionTimeMap = {}
    for entry in parent.findall(tag):
        key_element = entry.find("key")
        value_element = entry.find("value")
        if key_element is None or value_element is None:
            continue
        key = str(key_element.text or "")
        value = str(value_element.text or "")
        out[key] = value
    return out
