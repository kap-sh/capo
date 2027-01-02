"""Generated from Smithy shape ``com.amazonaws.kafka#EncryptionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.encryption_at_rest
    import capo_kafka.types.encryption_in_transit


class EncryptionInfo(TypedDict, closed=True):
    encryption_at_rest: NotRequired[
        "capo_kafka.types.encryption_at_rest.EncryptionAtRest"
    ]
    """<p>The data-volume encryption details.</p>"""
    encryption_in_transit: NotRequired[
        "capo_kafka.types.encryption_in_transit.EncryptionInTransit"
    ]
    """<p>The details for encryption in transit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionInfo) -> dict:
    out: dict = {}
    if "encryption_at_rest" in value:
        import capo_kafka.types.encryption_at_rest

        out["encryptionAtRest"] = capo_kafka.types.encryption_at_rest._serialize_json(
            value["encryption_at_rest"]
        )
    if "encryption_in_transit" in value:
        import capo_kafka.types.encryption_in_transit

        out["encryptionInTransit"] = (
            capo_kafka.types.encryption_in_transit._serialize_json(
                value["encryption_in_transit"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EncryptionInfo:
    out: EncryptionInfo = {}  # type: ignore[typeddict-item]
    if data.get("encryptionAtRest") is not None:
        import capo_kafka.types.encryption_at_rest

        out["encryption_at_rest"] = (
            capo_kafka.types.encryption_at_rest._deserialize_json(
                data["encryptionAtRest"]
            )
        )
    if data.get("encryptionInTransit") is not None:
        import capo_kafka.types.encryption_in_transit

        out["encryption_in_transit"] = (
            capo_kafka.types.encryption_in_transit._deserialize_json(
                data["encryptionInTransit"]
            )
        )
    return out
