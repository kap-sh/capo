"""Generated from Smithy shape ``com.amazonaws.medialive#SrtCallerDecryption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.algorithm


class SrtCallerDecryption(TypedDict, closed=True):
    algorithm: NotRequired["capo_medialive.types.algorithm.Algorithm"]
    """The algorithm used to encrypt content."""
    passphrase_secret_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN for the secret in Secrets Manager. Someone in your organization must create a secret and provide you with its ARN. The secret holds the passphrase that MediaLive uses to decrypt the source content."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SrtCallerDecryption:
    out: SrtCallerDecryption = {}  # type: ignore[typeddict-item]
    if data.get("algorithm") is not None:
        import capo_medialive.types.algorithm

        out["algorithm"] = capo_medialive.types.algorithm._deserialize_json(
            data["algorithm"]
        )
    if data.get("passphraseSecretArn") is not None:
        out["passphrase_secret_arn"] = data["passphraseSecretArn"]
    return out
