"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#SigningAlgorithmType``."""

from typing import Literal, TypeAlias, cast

"""<p>Defines the Algorithm used to generate the certificate signing request</p>"""
SigningAlgorithmType: TypeAlias = Literal[
    "SHA224",
    "SHA256",
    "SHA384",
    "SHA512",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SigningAlgorithmType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> SigningAlgorithmType:
    return cast(SigningAlgorithmType, data)
