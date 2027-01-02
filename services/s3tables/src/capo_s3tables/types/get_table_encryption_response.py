"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableEncryptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3tables.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3tables.types.encryption_configuration


class GetTableEncryptionResponse(TypedDict, closed=True):
    encryption_configuration: (
        "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
    )
    """<p>The encryption configuration for the table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTableEncryptionResponse:
    out: GetTableEncryptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("encryptionConfiguration") is not None:
        import capo_s3tables.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_s3tables.types.encryption_configuration._deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetTableEncryptionResponse.encryption_configuration required"
        )
    return out
