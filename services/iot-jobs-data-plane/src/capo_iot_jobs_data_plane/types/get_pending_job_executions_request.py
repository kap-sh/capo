"""Generated from Smithy shape ``com.amazonaws.iotjobsdataplane#GetPendingJobExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_jobs_data_plane.types.thing_name


class GetPendingJobExecutionsRequest(TypedDict, closed=True):
    thing_name: "capo_iot_jobs_data_plane.types.thing_name.ThingName"
    """<p>The name of the thing that is executing the job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPendingJobExecutionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPendingJobExecutionsRequest:
    out: GetPendingJobExecutionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    return out
