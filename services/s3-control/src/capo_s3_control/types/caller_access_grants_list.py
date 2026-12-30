"""Generated from Smithy shape ``com.amazonaws.s3control#CallerAccessGrantsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.list_caller_access_grants_entry

CallerAccessGrantsList: TypeAlias = list[
    "capo_s3_control.types.list_caller_access_grants_entry.ListCallerAccessGrantsEntry"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> CallerAccessGrantsList:
    import capo_s3_control.types.list_caller_access_grants_entry

    out: CallerAccessGrantsList = []
    for child in el.findall("AccessGrant"):
        out.append(
            capo_s3_control.types.list_caller_access_grants_entry.deserialize_xml(child)
        )
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> CallerAccessGrantsList:
    import capo_s3_control.types.list_caller_access_grants_entry

    out: CallerAccessGrantsList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.list_caller_access_grants_entry.deserialize_xml(child)
        )
    return out
