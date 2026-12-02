"""Generated from Smithy shape ``com.amazonaws.connect#VoicemailRecordingReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.reference_key
    import capo_connect.types.reference_status
    import capo_connect.types.reference_value


class VoicemailRecordingReference(TypedDict, closed=True):
    name: NotRequired["capo_connect.types.reference_key.ReferenceKey"]
    """<p>Identifier of the voicemail recording reference.</p>"""
    value: NotRequired["capo_connect.types.reference_value.ReferenceValue"]
    """<p>The location path of the voicemail recording reference.</p>"""
    status: NotRequired["capo_connect.types.reference_status.ReferenceStatus"]
    """<p>Status of the voicemail recording reference type.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the voicemail recording reference.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: VoicemailRecordingReference) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "value" in value:
        out["Value"] = value["value"]
    if "status" in value:
        import capo_connect.types.reference_status

        out["Status"] = capo_connect.types.reference_status.serialize_json(
            value["status"]
        )
    if "arn" in value:
        out["Arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> VoicemailRecordingReference:
    out: VoicemailRecordingReference = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Status") is not None:
        import capo_connect.types.reference_status

        out["status"] = capo_connect.types.reference_status.deserialize_json(
            data["Status"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
