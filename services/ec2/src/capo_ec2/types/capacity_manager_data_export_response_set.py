"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerDataExportResponseSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_manager_data_export_response

CapacityManagerDataExportResponseSet: TypeAlias = list[
    "capo_ec2.types.capacity_manager_data_export_response.CapacityManagerDataExportResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityManagerDataExportResponseSet:
    import capo_ec2.types.capacity_manager_data_export_response

    out: CapacityManagerDataExportResponseSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.capacity_manager_data_export_response._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> CapacityManagerDataExportResponseSet:
    import capo_ec2.types.capacity_manager_data_export_response

    out: CapacityManagerDataExportResponseSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.capacity_manager_data_export_response._deserialize_ec2_query(
                child
            )
        )
    return out
