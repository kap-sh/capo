"""Generated from Smithy shape ``com.amazonaws.qapps#UpdateQAppSessionMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.instance_id
    import capo_qapps.types.session_name
    import capo_qapps.types.session_sharing_configuration
    import capo_qapps.types.uuid


class UpdateQAppSessionMetadataInput(TypedDict, closed=True):
    instance_id: "capo_qapps.types.instance_id.InstanceId"
    """<p>The unique identifier of the Amazon Q Business application environment instance.</p>"""
    session_id: "capo_qapps.types.uuid.UUID"
    """<p>The unique identifier of the Q App session to update configuration for.</p>"""
    session_name: NotRequired["capo_qapps.types.session_name.SessionName"]
    """<p>The new name for the Q App session.</p>"""
    sharing_configuration: (
        "capo_qapps.types.session_sharing_configuration.SessionSharingConfiguration"
    )
    """<p>The new sharing configuration for the Q App data collection session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQAppSessionMetadataInput) -> dict:
    out: dict = {}
    out["sessionId"] = value["session_id"]
    if "session_name" in value:
        out["sessionName"] = value["session_name"]
    import capo_qapps.types.session_sharing_configuration

    out["sharingConfiguration"] = (
        capo_qapps.types.session_sharing_configuration._serialize_json(
            value["sharing_configuration"]
        )
    )
    return out
