"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#AuthenticationMethod``."""

from typing import Literal, TypeAlias

AuthenticationMethod: TypeAlias = Literal[
    "X509ClientCertificate",
    "SignatureVersion4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AuthenticationMethod) -> str:
    return value
