"""Generated from Smithy shape ``com.amazonaws.panorama#SignalApplicationInstanceNodeInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_id


class SignalApplicationInstanceNodeInstancesResponse(TypedDict, closed=True):
    application_instance_id: (
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    )
    """<p>An application instance ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignalApplicationInstanceNodeInstancesResponse:
    out: SignalApplicationInstanceNodeInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationInstanceId") is not None:
        out["application_instance_id"] = data["ApplicationInstanceId"]
    else:
        out["application_instance_id"] = ""
    return out
