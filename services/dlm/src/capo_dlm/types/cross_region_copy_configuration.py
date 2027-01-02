"""Generated from Smithy shape ``com.amazonaws.dlm#CrossRegionCopyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.copy_interval
    import capo_dlm.types.cross_region_copy_destination_list


class CrossRegionCopyConfiguration(TypedDict, closed=True):
    copy_interval: NotRequired["capo_dlm.types.copy_interval.CopyInterval"]
    """<p>Specifies how often the policy copies snapshots to the destination Regions. The first cross-Region copy is created after the first snapshot of the volume completes in-region. After that, the policy copies cross-Region at the specified interval, each time copying the most recent completed snapshot of the volume.</p>"""
    destinations: NotRequired[
        "capo_dlm.types.cross_region_copy_destination_list.CrossRegionCopyDestinationList"
    ]
    """<p>The destination Regions for the snapshot copies, specified as a list of <code>CrossRegionCopyTarget</code>. You can specify up to 3 destinations. You can specify each Region only once, and you can't specify the Region in which the policy is created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CrossRegionCopyConfiguration) -> dict:
    out: dict = {}
    if "copy_interval" in value:
        import capo_dlm.types.copy_interval

        out["CopyInterval"] = capo_dlm.types.copy_interval._serialize_json(
            value["copy_interval"]
        )
    if "destinations" in value:
        import capo_dlm.types.cross_region_copy_destination_list

        out["Destinations"] = (
            capo_dlm.types.cross_region_copy_destination_list._serialize_json(
                value["destinations"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CrossRegionCopyConfiguration:
    out: CrossRegionCopyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CopyInterval") is not None:
        import capo_dlm.types.copy_interval

        out["copy_interval"] = capo_dlm.types.copy_interval._deserialize_json(
            data["CopyInterval"]
        )
    if data.get("Destinations") is not None:
        import capo_dlm.types.cross_region_copy_destination_list

        out["destinations"] = (
            capo_dlm.types.cross_region_copy_destination_list._deserialize_json(
                data["Destinations"]
            )
        )
    return out
