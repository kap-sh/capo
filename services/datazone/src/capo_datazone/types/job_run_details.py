"""Generated from Smithy shape ``com.amazonaws.datazone#JobRunDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.lineage_run_details


class JobRunDetailsLineageRunDetailsMember(TypedDict, closed=True):
    lineageRunDetails: "capo_datazone.types.lineage_run_details.LineageRunDetails"


JobRunDetails: TypeAlias = JobRunDetailsLineageRunDetailsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobRunDetails:
    if data.get("lineageRunDetails") is not None:
        import capo_datazone.types.lineage_run_details

        return {
            "lineageRunDetails": capo_datazone.types.lineage_run_details._deserialize_json(
                data["lineageRunDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("JobRunDetails: no recognized variant key")
