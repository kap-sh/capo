"""Generated from Smithy shape ``com.amazonaws.athena#CreateCapacityReservationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.capacity_reservation_name
    import capo_athena.types.tag_list
    import capo_athena.types.target_dpus_integer


class CreateCapacityReservationInput(TypedDict, closed=True):
    target_dpus: "capo_athena.types.target_dpus_integer.TargetDpusInteger"
    """<p>The number of requested data processing units.</p>"""
    name: "capo_athena.types.capacity_reservation_name.CapacityReservationName"
    """<p>The name of the capacity reservation to create.</p>"""
    tags: NotRequired["capo_athena.types.tag_list.TagList"]
    """<p>The tags for the capacity reservation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCapacityReservationInput) -> dict:
    out: dict = {}
    out["TargetDpus"] = value["target_dpus"]
    out["Name"] = value["name"]
    if "tags" in value:
        import capo_athena.types.tag_list

        out["Tags"] = capo_athena.types.tag_list._serialize_json(value["tags"])
    return out
