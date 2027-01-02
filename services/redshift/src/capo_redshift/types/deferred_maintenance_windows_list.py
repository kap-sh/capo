"""Generated from Smithy shape ``com.amazonaws.redshift#DeferredMaintenanceWindowsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.deferred_maintenance_window

DeferredMaintenanceWindowsList: TypeAlias = list[
    "capo_redshift.types.deferred_maintenance_window.DeferredMaintenanceWindow"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeferredMaintenanceWindowsList:
    import capo_redshift.types.deferred_maintenance_window

    out: DeferredMaintenanceWindowsList = []
    for child in el.findall("DeferredMaintenanceWindow"):
        out.append(
            capo_redshift.types.deferred_maintenance_window._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DeferredMaintenanceWindowsList:
    import capo_redshift.types.deferred_maintenance_window

    out: DeferredMaintenanceWindowsList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.deferred_maintenance_window._deserialize_query(child)
        )
    return out
