"""Generated from Smithy shape ``com.amazonaws.servicecatalog#SourceProvisioningArtifactPropertiesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioning_artifact_property_name
    import capo_service_catalog.types.provisioning_artifact_property_value

SourceProvisioningArtifactPropertiesMap: TypeAlias = dict[
    "capo_service_catalog.types.provisioning_artifact_property_name.ProvisioningArtifactPropertyName",
    "capo_service_catalog.types.provisioning_artifact_property_value.ProvisioningArtifactPropertyValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    input_to_serialize: SourceProvisioningArtifactPropertiesMap,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.provisioning_artifact_property_name

        out[
            capo_service_catalog.types.provisioning_artifact_property_name._serialize_aws_json_1_1(
                key
            )
        ] = value
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(
    input_to_serialize: SourceProvisioningArtifactPropertiesMap,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.provisioning_artifact_property_name

        out[
            capo_service_catalog.types.provisioning_artifact_property_name._serialize_cbor(
                key
            )
        ] = value
    return out
