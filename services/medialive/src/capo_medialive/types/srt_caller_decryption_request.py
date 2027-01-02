"""Generated from Smithy shape ``com.amazonaws.medialive#SrtCallerDecryptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.algorithm


class SrtCallerDecryptionRequest(TypedDict, closed=True):
    algorithm: NotRequired["capo_medialive.types.algorithm.Algorithm"]
    """The algorithm used to encrypt content."""
    passphrase_secret_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN for the secret in Secrets Manager. Someone in your organization must create a secret and provide you with its ARN. This secret holds the passphrase that MediaLive will use to decrypt the source content."""


# --- restJson1 ser/de ---
def _serialize_json(value: SrtCallerDecryptionRequest) -> dict:
    out: dict = {}
    if "algorithm" in value:
        import capo_medialive.types.algorithm

        out["algorithm"] = capo_medialive.types.algorithm._serialize_json(
            value["algorithm"]
        )
    if "passphrase_secret_arn" in value:
        out["passphraseSecretArn"] = value["passphrase_secret_arn"]
    return out
