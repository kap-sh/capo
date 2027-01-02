"""Generated from Smithy shape ``com.amazonaws.opensearch#EncryptionAtRestOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_opensearch.errors import DeserializationError

if TYPE_CHECKING:
    import capo_opensearch.types.encryption_at_rest_options
    import capo_opensearch.types.option_status


class EncryptionAtRestOptionsStatus(TypedDict, closed=True):
    options: "capo_opensearch.types.encryption_at_rest_options.EncryptionAtRestOptions"
    """<p>Encryption at rest options for the specified domain.</p>"""
    status: "capo_opensearch.types.option_status.OptionStatus"
    """<p>The status of the encryption at rest options for the specified domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EncryptionAtRestOptionsStatus:
    out: EncryptionAtRestOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_opensearch.types.encryption_at_rest_options

        out["options"] = (
            capo_opensearch.types.encryption_at_rest_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("EncryptionAtRestOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_opensearch.types.option_status

        out["status"] = capo_opensearch.types.option_status._deserialize_json(
            data["Status"]
        )
    else:
        raise DeserializationError("EncryptionAtRestOptionsStatus.status required")
    return out
