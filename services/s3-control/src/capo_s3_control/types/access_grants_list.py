"""Generated from Smithy shape ``com.amazonaws.s3control#AccessGrantsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.list_access_grant_entry

AccessGrantsList: TypeAlias = list[
    "capo_s3_control.types.list_access_grant_entry.ListAccessGrantEntry"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AccessGrantsList:
    import capo_s3_control.types.list_access_grant_entry

    out: AccessGrantsList = []
    for child in el.findall("AccessGrant"):
        out.append(
            capo_s3_control.types.list_access_grant_entry._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AccessGrantsList:
    import capo_s3_control.types.list_access_grant_entry

    out: AccessGrantsList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.list_access_grant_entry._deserialize_xml(child)
        )
    return out
