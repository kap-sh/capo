"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncRedaction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.pii_entity_type


class SyncRedaction(TypedDict, closed=True):
    type: NotRequired["capo_transcribe.types.pii_entity_type.PiiEntityType"]
    """<p>The type of PII that was redacted, for example <code>NAME</code> or <code>SSN</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SyncRedaction:
    out: SyncRedaction = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_transcribe.types.pii_entity_type

        out["type"] = capo_transcribe.types.pii_entity_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SyncRedaction:
    out: SyncRedaction = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_transcribe.types.pii_entity_type

        out["type"] = capo_transcribe.types.pii_entity_type._deserialize_cbor(
            data["Type"]
        )
    return out
