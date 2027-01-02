"""Generated from Smithy shape ``com.amazonaws.redshift#TrackList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.maintenance_track

TrackList: TypeAlias = list["capo_redshift.types.maintenance_track.MaintenanceTrack"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TrackList:
    import capo_redshift.types.maintenance_track

    out: TrackList = []
    for child in el.findall("MaintenanceTrack"):
        out.append(capo_redshift.types.maintenance_track._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TrackList:
    import capo_redshift.types.maintenance_track

    out: TrackList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.maintenance_track._deserialize_query(child))
    return out
