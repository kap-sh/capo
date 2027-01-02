"""Generated from Smithy shape ``com.amazonaws.servicecatalog#SourceProvisioningArtifactProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.source_provisioning_artifact_properties_map

SourceProvisioningArtifactProperties: TypeAlias = list[
    "capo_service_catalog.types.source_provisioning_artifact_properties_map.SourceProvisioningArtifactPropertiesMap"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceProvisioningArtifactProperties) -> list:
    import capo_service_catalog.types.source_provisioning_artifact_properties_map

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.source_provisioning_artifact_properties_map._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SourceProvisioningArtifactProperties) -> list:
    import capo_service_catalog.types.source_provisioning_artifact_properties_map

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.source_provisioning_artifact_properties_map._serialize_cbor(
                item
            )
        )
    return out
