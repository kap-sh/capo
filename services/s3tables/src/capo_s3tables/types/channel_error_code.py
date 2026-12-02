"""Generated from Smithy shape ``com.amazonaws.s3tables#ChannelErrorCode``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the code of an error that requires your action and that is blocking a channel from committing rows to the table. The following values are possible:</p> <ul> <li> <p> <code>kms_access_denied</code> – Amazon S3 Tables doesn't have permission to use the table's AWS Key Management Service (AWS KMS) key. To resolve this error, update the key policy so that Amazon S3 Tables can use the key.</p> </li> <li> <p> <code>kms_key_disabled</code> – The table's AWS KMS key is disabled, pending deletion, or pending import. To resolve this error, enable the key, cancel its scheduled deletion, or import its key material.</p> </li> <li> <p> <code>kms_key_not_found</code> – The table's AWS KMS key doesn't exist, for example because the key was deleted. You can't recover a deleted key or change the encryption key of an existing table. To continue writing rows, create a table that uses a KMS key that exists, and write rows to that table.</p> </li> </ul>"""
ChannelErrorCode: TypeAlias = Literal[
    "kms_key_disabled",
    "kms_access_denied",
    "kms_key_not_found",
]


# --- restJson1 ser/de ---
def serialize_json(value: ChannelErrorCode) -> str:
    return value


def deserialize_json(data: str) -> ChannelErrorCode:
    return cast(ChannelErrorCode, data)
