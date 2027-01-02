"""Generated from Smithy shape ``com.amazonaws.s3control#AccessGrantsLocationsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.list_access_grants_locations_entry

AccessGrantsLocationsList: TypeAlias = list[
    "capo_s3_control.types.list_access_grants_locations_entry.ListAccessGrantsLocationsEntry"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AccessGrantsLocationsList:
    import capo_s3_control.types.list_access_grants_locations_entry

    out: AccessGrantsLocationsList = []
    for child in el.findall("AccessGrantsLocation"):
        out.append(
            capo_s3_control.types.list_access_grants_locations_entry._deserialize_xml(
                child
            )
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> AccessGrantsLocationsList:
    import capo_s3_control.types.list_access_grants_locations_entry

    out: AccessGrantsLocationsList = []
    for child in parent.findall(tag):
        out.append(
            capo_s3_control.types.list_access_grants_locations_entry._deserialize_xml(
                child
            )
        )
    return out
