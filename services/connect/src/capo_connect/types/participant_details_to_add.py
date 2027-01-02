"""Generated from Smithy shape ``com.amazonaws.connect#ParticipantDetailsToAdd``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.display_name
    import capo_connect.types.participant_capabilities
    import capo_connect.types.participant_role


class ParticipantDetailsToAdd(TypedDict, closed=True):
    participant_role: NotRequired["capo_connect.types.participant_role.ParticipantRole"]
    """<p>The role of the participant being added.</p>"""
    display_name: NotRequired["capo_connect.types.display_name.DisplayName"]
    """<p>The display name of the participant.</p>"""
    participant_capabilities: NotRequired[
        "capo_connect.types.participant_capabilities.ParticipantCapabilities"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantDetailsToAdd) -> dict:
    out: dict = {}
    if "participant_role" in value:
        import capo_connect.types.participant_role

        out["ParticipantRole"] = capo_connect.types.participant_role._serialize_json(
            value["participant_role"]
        )
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "participant_capabilities" in value:
        import capo_connect.types.participant_capabilities

        out["ParticipantCapabilities"] = (
            capo_connect.types.participant_capabilities._serialize_json(
                value["participant_capabilities"]
            )
        )
    return out
