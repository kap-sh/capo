"""Generated from Smithy shape ``com.amazonaws.connecthealth#GetMedicalScribeListeningSessionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.medical_scribe_listening_session_details


class GetMedicalScribeListeningSessionOutput(TypedDict, closed=True):
    medical_scribe_listening_session_details: NotRequired[
        "capo_connecthealth.types.medical_scribe_listening_session_details.MedicalScribeListeningSessionDetails"
    ]
    """<p>Details about the Medical Scribe listening session</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMedicalScribeListeningSessionOutput:
    out: GetMedicalScribeListeningSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("medicalScribeListeningSessionDetails") is not None:
        import capo_connecthealth.types.medical_scribe_listening_session_details

        out["medical_scribe_listening_session_details"] = (
            capo_connecthealth.types.medical_scribe_listening_session_details._deserialize_json(
                data["medicalScribeListeningSessionDetails"]
            )
        )
    return out
