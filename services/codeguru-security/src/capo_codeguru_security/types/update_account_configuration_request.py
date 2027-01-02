"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#UpdateAccountConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeguru_security.types.encryption_config


class UpdateAccountConfigurationRequest(TypedDict, closed=True):
    encryption_config: "capo_codeguru_security.types.encryption_config.EncryptionConfig"
    """<p>The customer-managed KMS key ARN you want to use for encryption. If not specified, CodeGuru Security will use an AWS-managed key for encryption. If you previously specified a customer-managed KMS key and want CodeGuru Security to use an AWS-managed key for encryption instead, pass nothing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAccountConfigurationRequest) -> dict:
    out: dict = {}
    import capo_codeguru_security.types.encryption_config

    out["encryptionConfig"] = (
        capo_codeguru_security.types.encryption_config._serialize_json(
            value["encryption_config"]
        )
    )
    return out
