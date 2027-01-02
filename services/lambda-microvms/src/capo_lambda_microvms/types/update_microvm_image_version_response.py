"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#UpdateMicrovmImageVersionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_lambda_microvms.types.capability_list
    import capo_lambda_microvms.types.code_artifact
    import capo_lambda_microvms.types.cpu_configuration_list
    import capo_lambda_microvms.types.environment_variable_map
    import capo_lambda_microvms.types.hooks
    import capo_lambda_microvms.types.kms_key_identifier
    import capo_lambda_microvms.types.logging
    import capo_lambda_microvms.types.microvm_image_version_state
    import capo_lambda_microvms.types.microvm_image_version_status
    import capo_lambda_microvms.types.network_connector_list
    import capo_lambda_microvms.types.non_blank_string
    import capo_lambda_microvms.types.resources_list
    import capo_lambda_microvms.types.role_arn
    import capo_lambda_microvms.types.tags
    import capo_lambda_microvms.types.version


class UpdateMicrovmImageVersionResponse(TypedDict, closed=True):
    base_image_arn: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The ARN of the base MicroVM image used.</p>"""
    base_image_version: NotRequired["capo_lambda_microvms.types.version.Version"]
    """<p>The specific version of the base MicroVM image.</p>"""
    build_role_arn: "capo_lambda_microvms.types.role_arn.RoleArn"
    """<p>The ARN of the IAM build role.</p>"""
    description: NotRequired["str"]
    """<p>The description of the version.</p>"""
    code_artifact: "capo_lambda_microvms.types.code_artifact.CodeArtifact"
    """<p>The code artifact for this version.</p>"""
    logging: NotRequired["capo_lambda_microvms.types.logging.Logging"]
    """<p>The logging configuration for this version.</p>"""
    egress_network_connectors: NotRequired[
        "capo_lambda_microvms.types.network_connector_list.NetworkConnectorList"
    ]
    """<p>The list of egress network connectors available to the MicroVM at image build time.</p>"""
    cpu_configurations: NotRequired[
        "capo_lambda_microvms.types.cpu_configuration_list.CpuConfigurationList"
    ]
    """<p>The list of supported CPU configurations for the MicroVM.</p>"""
    resources: NotRequired["capo_lambda_microvms.types.resources_list.ResourcesList"]
    """<p>The resource requirements for the MicroVM.</p>"""
    additional_os_capabilities: NotRequired[
        "capo_lambda_microvms.types.capability_list.CapabilityList"
    ]
    """<p>Additional OS capabilities granted to the MicroVM runtime environment.</p>"""
    hooks: NotRequired["capo_lambda_microvms.types.hooks.Hooks"]
    environment_variables: NotRequired[
        "capo_lambda_microvms.types.environment_variable_map.EnvironmentVariableMap"
    ]
    """<p>Environment variables set in the MicroVM runtime environment.</p>"""
    kms_key_identifier: NotRequired[
        "capo_lambda_microvms.types.kms_key_identifier.KmsKeyIdentifier"
    ]
    """<p>The customer managed Amazon Web Services Key Management Service (Amazon Web Services KMS) key that encrypts the contents and metadata of your MicroVM image version. If you don't specify a key, your MicroVM image version uses an Amazon Web Services owned key.</p>"""
    image_arn: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The ARN of the MicroVM image.</p>"""
    image_version: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The version of the MicroVM image.</p>"""
    state: "capo_lambda_microvms.types.microvm_image_version_state.MicrovmImageVersionState"
    """<p>The current state of the version.</p>"""
    status: "capo_lambda_microvms.types.microvm_image_version_status.MicrovmImageVersionStatus"
    """<p>The availability status of the version: ACTIVE (can be used by RunMicrovm) or INACTIVE (blocked from launching new MicroVMs).</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the version was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the version was last updated.</p>"""
    state_reason: NotRequired["str"]
    """<p>The reason for the current state. For example, one or more builds failed.</p>"""
    tags: NotRequired["capo_lambda_microvms.types.tags.Tags"]
    """<p>Key-value pairs associated with the version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateMicrovmImageVersionResponse:
    out: UpdateMicrovmImageVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("baseImageArn") is not None:
        out["base_image_arn"] = data["baseImageArn"]
    else:
        out["base_image_arn"] = ""
    if data.get("baseImageVersion") is not None:
        out["base_image_version"] = data["baseImageVersion"]
    if data.get("buildRoleArn") is not None:
        out["build_role_arn"] = data["buildRoleArn"]
    else:
        out["build_role_arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("codeArtifact") is not None:
        import capo_lambda_microvms.types.code_artifact

        out["code_artifact"] = (
            capo_lambda_microvms.types.code_artifact._deserialize_json(
                data["codeArtifact"]
            )
        )
    else:
        out["code_artifact"] = {"$unknown": {"name": ""}}
    if data.get("logging") is not None:
        import capo_lambda_microvms.types.logging

        out["logging"] = capo_lambda_microvms.types.logging._deserialize_json(
            data["logging"]
        )
    if data.get("egressNetworkConnectors") is not None:
        import capo_lambda_microvms.types.network_connector_list

        out["egress_network_connectors"] = (
            capo_lambda_microvms.types.network_connector_list._deserialize_json(
                data["egressNetworkConnectors"]
            )
        )
    if data.get("cpuConfigurations") is not None:
        import capo_lambda_microvms.types.cpu_configuration_list

        out["cpu_configurations"] = (
            capo_lambda_microvms.types.cpu_configuration_list._deserialize_json(
                data["cpuConfigurations"]
            )
        )
    if data.get("resources") is not None:
        import capo_lambda_microvms.types.resources_list

        out["resources"] = capo_lambda_microvms.types.resources_list._deserialize_json(
            data["resources"]
        )
    if data.get("additionalOsCapabilities") is not None:
        import capo_lambda_microvms.types.capability_list

        out["additional_os_capabilities"] = (
            capo_lambda_microvms.types.capability_list._deserialize_json(
                data["additionalOsCapabilities"]
            )
        )
    if data.get("hooks") is not None:
        import capo_lambda_microvms.types.hooks

        out["hooks"] = capo_lambda_microvms.types.hooks._deserialize_json(data["hooks"])
    if data.get("environmentVariables") is not None:
        import capo_lambda_microvms.types.environment_variable_map

        out["environment_variables"] = (
            capo_lambda_microvms.types.environment_variable_map._deserialize_json(
                data["environmentVariables"]
            )
        )
    if data.get("kmsKeyIdentifier") is not None:
        out["kms_key_identifier"] = data["kmsKeyIdentifier"]
    if data.get("imageArn") is not None:
        out["image_arn"] = data["imageArn"]
    else:
        out["image_arn"] = ""
    if data.get("imageVersion") is not None:
        out["image_version"] = data["imageVersion"]
    else:
        out["image_version"] = ""
    if data.get("state") is not None:
        import capo_lambda_microvms.types.microvm_image_version_state

        out["state"] = (
            capo_lambda_microvms.types.microvm_image_version_state._deserialize_json(
                data["state"]
            )
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_lambda_microvms.types.microvm_image_version_state.MicrovmImageVersionState",
            "",
        )
    if data.get("status") is not None:
        import capo_lambda_microvms.types.microvm_image_version_status

        out["status"] = (
            capo_lambda_microvms.types.microvm_image_version_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_lambda_microvms.types.microvm_image_version_status.MicrovmImageVersionStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_lambda_microvms.types._prelude.timestamp

        out["created_at"] = (
            capo_lambda_microvms.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_lambda_microvms.types._prelude.timestamp

        out["updated_at"] = (
            capo_lambda_microvms.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("stateReason") is not None:
        out["state_reason"] = data["stateReason"]
    if data.get("tags") is not None:
        import capo_lambda_microvms.types.tags

        out["tags"] = capo_lambda_microvms.types.tags._deserialize_json(data["tags"])
    return out


def _redact_sensitive(value: UpdateMicrovmImageVersionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_lambda_microvms.types.environment_variable_map

        out["environment_variables"] = (
            capo_lambda_microvms.types.environment_variable_map._redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
