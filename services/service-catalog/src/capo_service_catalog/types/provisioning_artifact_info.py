"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisioningArtifactInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioning_artifact_info_key
    import capo_service_catalog.types.provisioning_artifact_info_value

ProvisioningArtifactInfo: TypeAlias = dict[
    "capo_service_catalog.types.provisioning_artifact_info_key.ProvisioningArtifactInfoKey",
    "capo_service_catalog.types.provisioning_artifact_info_value.ProvisioningArtifactInfoValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ProvisioningArtifactInfo) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProvisioningArtifactInfo:
    out: ProvisioningArtifactInfo = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: ProvisioningArtifactInfo) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> ProvisioningArtifactInfo:
    out: ProvisioningArtifactInfo = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
