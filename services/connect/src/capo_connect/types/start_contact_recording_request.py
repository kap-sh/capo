"""Generated from Smithy shape ``com.amazonaws.connect#StartContactRecordingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id
    import capo_connect.types.instance_id
    import capo_connect.types.voice_recording_configuration


class StartContactRecordingRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the contact.</p>"""
    initial_contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the contact. This is the identifier of the contact associated with the first interaction with the contact center.</p>"""
    voice_recording_configuration: (
        "capo_connect.types.voice_recording_configuration.VoiceRecordingConfiguration"
    )
    """<p>The person being recorded.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartContactRecordingRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    out["ContactId"] = value["contact_id"]
    out["InitialContactId"] = value["initial_contact_id"]
    import capo_connect.types.voice_recording_configuration

    out["VoiceRecordingConfiguration"] = (
        capo_connect.types.voice_recording_configuration._serialize_json(
            value["voice_recording_configuration"]
        )
    )
    return out
