"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#UpdateAccountConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codeguru_security.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codeguru_security.types.encryption_config


class UpdateAccountConfigurationResponse(TypedDict, closed=True):
    encryption_config: "capo_codeguru_security.types.encryption_config.EncryptionConfig"
    """<p>An <code>EncryptionConfig</code> object that contains the KMS key ARN that is used for encryption. If you did not specify a customer-managed KMS key in the request, returns empty. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccountConfigurationResponse:
    out: UpdateAccountConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("encryptionConfig") is not None:
        import capo_codeguru_security.types.encryption_config

        out["encryption_config"] = (
            capo_codeguru_security.types.encryption_config._deserialize_json(
                data["encryptionConfig"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAccountConfigurationResponse.encryption_config required"
        )
    return out
