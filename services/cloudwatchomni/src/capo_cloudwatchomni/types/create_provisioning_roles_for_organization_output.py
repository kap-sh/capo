"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateProvisioningRolesForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.agent_core_evaluation_role
    import capo_cloudwatchomni.types.dataset_integration_role
    import capo_cloudwatchomni.types.provisioning_role
    import capo_cloudwatchomni.types.space_data_access_role


class CreateProvisioningRolesForOrganizationOutput(TypedDict, closed=True):
    provisioning_role: "capo_cloudwatchomni.types.provisioning_role.ProvisioningRole"
    """The provisioning role in the target account."""
    space_data_access_role: (
        "capo_cloudwatchomni.types.space_data_access_role.SpaceDataAccessRole"
    )
    """The space data access role in the target account."""
    dataset_integration_role: (
        "capo_cloudwatchomni.types.dataset_integration_role.DatasetIntegrationRole"
    )
    """The dataset integration role in the target account."""
    agent_core_evaluation_role: NotRequired[
        "capo_cloudwatchomni.types.agent_core_evaluation_role.AgentCoreEvaluationRole"
    ]
    """The AgentCore evaluation role in the target account, for the service's Region. Present only when `agentCoreEvaluationRoleConfiguration` is set."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProvisioningRolesForOrganizationOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.provisioning_role

    out["provisioningRole"] = (
        capo_cloudwatchomni.types.provisioning_role.serialize_cbor(
            value["provisioning_role"]
        )
    )
    import capo_cloudwatchomni.types.space_data_access_role

    out["spaceDataAccessRole"] = (
        capo_cloudwatchomni.types.space_data_access_role.serialize_cbor(
            value["space_data_access_role"]
        )
    )
    import capo_cloudwatchomni.types.dataset_integration_role

    out["datasetIntegrationRole"] = (
        capo_cloudwatchomni.types.dataset_integration_role.serialize_cbor(
            value["dataset_integration_role"]
        )
    )
    if "agent_core_evaluation_role" in value:
        import capo_cloudwatchomni.types.agent_core_evaluation_role

        out["agentCoreEvaluationRole"] = (
            capo_cloudwatchomni.types.agent_core_evaluation_role.serialize_cbor(
                value["agent_core_evaluation_role"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CreateProvisioningRolesForOrganizationOutput:
    out: CreateProvisioningRolesForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("provisioningRole") is not None:
        import capo_cloudwatchomni.types.provisioning_role

        out["provisioning_role"] = (
            capo_cloudwatchomni.types.provisioning_role.deserialize_cbor(
                data["provisioningRole"]
            )
        )
    else:
        raise DeserializationError(
            "CreateProvisioningRolesForOrganizationOutput.provisioning_role required"
        )
    if data.get("spaceDataAccessRole") is not None:
        import capo_cloudwatchomni.types.space_data_access_role

        out["space_data_access_role"] = (
            capo_cloudwatchomni.types.space_data_access_role.deserialize_cbor(
                data["spaceDataAccessRole"]
            )
        )
    else:
        raise DeserializationError(
            "CreateProvisioningRolesForOrganizationOutput.space_data_access_role required"
        )
    if data.get("datasetIntegrationRole") is not None:
        import capo_cloudwatchomni.types.dataset_integration_role

        out["dataset_integration_role"] = (
            capo_cloudwatchomni.types.dataset_integration_role.deserialize_cbor(
                data["datasetIntegrationRole"]
            )
        )
    else:
        raise DeserializationError(
            "CreateProvisioningRolesForOrganizationOutput.dataset_integration_role required"
        )
    if data.get("agentCoreEvaluationRole") is not None:
        import capo_cloudwatchomni.types.agent_core_evaluation_role

        out["agent_core_evaluation_role"] = (
            capo_cloudwatchomni.types.agent_core_evaluation_role.deserialize_cbor(
                data["agentCoreEvaluationRole"]
            )
        )
    return out
