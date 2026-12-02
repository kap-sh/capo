"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncRedaction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.pii_entity_type


class SyncRedaction(TypedDict, closed=True):
    type: NotRequired["capo_transcribe.types.pii_entity_type.PiiEntityType"]
    """<p>The type of PII that was redacted, for example <code>NAME</code> or <code>SSN</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SyncRedaction) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_transcribe.types.pii_entity_type

        out["Type"] = capo_transcribe.types.pii_entity_type.serialize_aws_json_1_1(
            value["type"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SyncRedaction:
    out: SyncRedaction = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_transcribe.types.pii_entity_type

        out["type"] = capo_transcribe.types.pii_entity_type.deserialize_aws_json_1_1(
            data["Type"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncRedaction) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_transcribe.types.pii_entity_type

        out["Type"] = capo_transcribe.types.pii_entity_type.serialize_cbor(
            value["type"]
        )
    return out


def deserialize_cbor(data: dict) -> SyncRedaction:
    out: SyncRedaction = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_transcribe.types.pii_entity_type

        out["type"] = capo_transcribe.types.pii_entity_type.deserialize_cbor(
            data["Type"]
        )
    return out
