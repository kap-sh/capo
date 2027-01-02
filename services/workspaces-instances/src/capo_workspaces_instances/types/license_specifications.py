"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#LicenseSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.license_configuration_request

LicenseSpecifications: TypeAlias = list[
    "capo_workspaces_instances.types.license_configuration_request.LicenseConfigurationRequest"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LicenseSpecifications) -> list:
    import capo_workspaces_instances.types.license_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.license_configuration_request._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LicenseSpecifications) -> list:
    import capo_workspaces_instances.types.license_configuration_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces_instances.types.license_configuration_request._serialize_cbor(
                item
            )
        )
    return out
