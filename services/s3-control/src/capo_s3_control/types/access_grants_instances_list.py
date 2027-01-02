"""Generated from Smithy shape ``com.amazonaws.s3control#AccessGrantsInstancesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.list_access_grants_instance_entry

AccessGrantsInstancesList: TypeAlias = list[
    "capo_s3_control.types.list_access_grants_instance_entry.ListAccessGrantsInstanceEntry"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AccessGrantsInstancesList:
    import capo_s3_control.types.list_access_grants_instance_entry

    out: AccessGrantsInstancesList = []
    for child in el.findall("AccessGrantsInstance"):
        out.append(
            capo_s3_control.types.list_access_grants_instance_entry._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AccessGrantsInstancesList:
    import capo_s3_control.types.list_access_grants_instance_entry

    out: AccessGrantsInstancesList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.list_access_grants_instance_entry._deserialize_xml(
                child
            )
        )
    return out
