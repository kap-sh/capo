"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisioningArtifactPropertyName``."""

from typing import Literal, TypeAlias

ProvisioningArtifactPropertyName: TypeAlias = Literal["Id",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProvisioningArtifactPropertyName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProvisioningArtifactPropertyName) -> str:
    return value
