"""Generated from Smithy shape ``com.amazonaws.transcribe#MedicalScribePatientContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.pronouns


class MedicalScribePatientContext(TypedDict, closed=True):
    pronouns: NotRequired["capo_transcribe.types.pronouns.Pronouns"]
    """<p>The patient's preferred pronouns that the user wants to provide as a context for clinical note generation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MedicalScribePatientContext) -> dict:
    out: dict = {}
    if "pronouns" in value:
        import capo_transcribe.types.pronouns

        out["Pronouns"] = capo_transcribe.types.pronouns._serialize_aws_json_1_1(
            value["pronouns"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MedicalScribePatientContext) -> dict:
    out: dict = {}
    if "pronouns" in value:
        import capo_transcribe.types.pronouns

        out["Pronouns"] = capo_transcribe.types.pronouns._serialize_cbor(
            value["pronouns"]
        )
    return out


def _redact_sensitive(value: MedicalScribePatientContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "pronouns" in value:
        out["pronouns"] = "*** Sensitive Data Redacted ***"
    return out
