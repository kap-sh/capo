"""Generated from Smithy shape ``com.amazonaws.odb#EncryptionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.encryption_key_configuration
    import capo_odb.types.encryption_key_provider


class EncryptionSummary(TypedDict, closed=True):
    encryption_key_provider: NotRequired[
        "capo_odb.types.encryption_key_provider.EncryptionKeyProvider"
    ]
    """<p>The provider of the encryption key used for the Autonomous Database.</p>"""
    encryption_key_configuration: NotRequired[
        "capo_odb.types.encryption_key_configuration.EncryptionKeyConfiguration"
    ]
    """<p>The configuration of the encryption key used for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EncryptionSummary:
    out: EncryptionSummary = {}  # type: ignore[typeddict-item]
    if data.get("encryptionKeyProvider") is not None:
        import capo_odb.types.encryption_key_provider

        out["encryption_key_provider"] = (
            capo_odb.types.encryption_key_provider._deserialize_aws_json_1_0(
                data["encryptionKeyProvider"]
            )
        )
    if data.get("encryptionKeyConfiguration") is not None:
        import capo_odb.types.encryption_key_configuration

        out["encryption_key_configuration"] = (
            capo_odb.types.encryption_key_configuration._deserialize_aws_json_1_0(
                data["encryptionKeyConfiguration"]
            )
        )
    return out
