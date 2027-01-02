"""Generated from Smithy shape ``com.amazonaws.securityhub#EncryptionKeyType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of key that Security Hub uses to encrypt the tenant data. Valid values are as follows:</p> <ul> <li> <p> <code>AWS_OWNED_KEY</code> – Security Hub uses an Amazon Web Services owned key. This is the default value.</p> </li> <li> <p> <code>CUSTOMER_MANAGED_KEY</code> – Security Hub uses the customer managed key in Key Management Service (KMS) that you specify in <code>KmsEncryptionKeyId</code>.</p> </li> </ul>"""
EncryptionKeyType: TypeAlias = Literal[
    "CUSTOMER_MANAGED_KEY",
    "AWS_OWNED_KEY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionKeyType) -> str:
    return value


def _deserialize_json(data: str) -> EncryptionKeyType:
    return cast(EncryptionKeyType, data)
