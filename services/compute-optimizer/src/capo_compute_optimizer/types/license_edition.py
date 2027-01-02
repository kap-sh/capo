"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LicenseEdition``."""

from typing import Literal, TypeAlias, cast

LicenseEdition: TypeAlias = Literal[
    "Enterprise",
    "Standard",
    "Free",
    "NoLicenseEditionFound",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> LicenseEdition:
    return cast(LicenseEdition, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> LicenseEdition:
    return cast(LicenseEdition, data)
