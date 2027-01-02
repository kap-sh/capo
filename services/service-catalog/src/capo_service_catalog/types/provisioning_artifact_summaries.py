"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisioningArtifactSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.provisioning_artifact_summary

ProvisioningArtifactSummaries: TypeAlias = list[
    "capo_service_catalog.types.provisioning_artifact_summary.ProvisioningArtifactSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProvisioningArtifactSummaries:
    import capo_service_catalog.types.provisioning_artifact_summary

    out: ProvisioningArtifactSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.provisioning_artifact_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProvisioningArtifactSummaries:
    import capo_service_catalog.types.provisioning_artifact_summary

    out: ProvisioningArtifactSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.provisioning_artifact_summary._deserialize_cbor(
                item
            )
        )
    return out
