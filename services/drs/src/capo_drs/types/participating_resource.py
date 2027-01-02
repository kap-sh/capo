"""Generated from Smithy shape ``com.amazonaws.drs#ParticipatingResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_status
    import capo_drs.types.participating_resource_id


class ParticipatingResource(TypedDict, closed=True):
    participating_resource_id: NotRequired[
        "capo_drs.types.participating_resource_id.ParticipatingResourceID"
    ]
    """<p>The ID of a participating resource.</p>"""
    launch_status: NotRequired["capo_drs.types.launch_status.LaunchStatus"]
    """<p>The launch status of a participating resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParticipatingResource:
    out: ParticipatingResource = {}  # type: ignore[typeddict-item]
    if data.get("participatingResourceID") is not None:
        import capo_drs.types.participating_resource_id

        out["participating_resource_id"] = (
            capo_drs.types.participating_resource_id._deserialize_json(
                data["participatingResourceID"]
            )
        )
    if data.get("launchStatus") is not None:
        out["launch_status"] = data["launchStatus"]
    return out
