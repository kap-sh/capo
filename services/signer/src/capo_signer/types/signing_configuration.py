"""Generated from Smithy shape ``com.amazonaws.signer#SigningConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_signer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_signer.types.encryption_algorithm_options
    import capo_signer.types.hash_algorithm_options


class SigningConfiguration(TypedDict, closed=True):
    encryption_algorithm_options: (
        "capo_signer.types.encryption_algorithm_options.EncryptionAlgorithmOptions"
    )
    """<p>The encryption algorithm options that are available for a code-signing job.</p>"""
    hash_algorithm_options: (
        "capo_signer.types.hash_algorithm_options.HashAlgorithmOptions"
    )
    """<p>The hash algorithm options that are available for a code-signing job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SigningConfiguration:
    out: SigningConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("encryptionAlgorithmOptions") is not None:
        import capo_signer.types.encryption_algorithm_options

        out["encryption_algorithm_options"] = (
            capo_signer.types.encryption_algorithm_options._deserialize_json(
                data["encryptionAlgorithmOptions"]
            )
        )
    else:
        raise DeserializationError(
            "SigningConfiguration.encryption_algorithm_options required"
        )
    if data.get("hashAlgorithmOptions") is not None:
        import capo_signer.types.hash_algorithm_options

        out["hash_algorithm_options"] = (
            capo_signer.types.hash_algorithm_options._deserialize_json(
                data["hashAlgorithmOptions"]
            )
        )
    else:
        raise DeserializationError(
            "SigningConfiguration.hash_algorithm_options required"
        )
    return out
