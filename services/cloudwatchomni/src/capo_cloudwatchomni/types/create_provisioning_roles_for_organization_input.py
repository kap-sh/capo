"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateProvisioningRolesForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.account_id
    import capo_cloudwatchomni.types.agent_core_evaluation_role_configuration
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.domain_id
    import capo_cloudwatchomni.types.space_data_access_role_configuration


class CreateProvisioningRolesForOrganizationInput(TypedDict, closed=True):
    domain_id: "capo_cloudwatchomni.types.domain_id.DomainId"
    """The ID of the organization domain."""
    target_account_id: "capo_cloudwatchomni.types.account_id.AccountId"
    """The ID of the member account to create the roles in."""
    space_data_access_role_configuration: NotRequired[
        "capo_cloudwatchomni.types.space_data_access_role_configuration.SpaceDataAccessRoleConfiguration"
    ]
    """Settings for the space data access role, which is always created. Omit for the default: only CloudWatchOmniSpaceAccessPolicy is attached."""
    agent_core_evaluation_role_configuration: NotRequired[
        "capo_cloudwatchomni.types.agent_core_evaluation_role_configuration.AgentCoreEvaluationRoleConfiguration"
    ]
    """Settings for the AgentCore evaluation role. Omit this to create none."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """A unique token that makes retries create a single set of roles. Reusing a token with different input is an error. A concurrent request with the same token returns a ConflictException and can be retried."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProvisioningRolesForOrganizationInput) -> dict:
    out: dict = {}
    out["domainId"] = value["domain_id"]
    out["targetAccountId"] = value["target_account_id"]
    if "space_data_access_role_configuration" in value:
        import capo_cloudwatchomni.types.space_data_access_role_configuration

        out["spaceDataAccessRoleConfiguration"] = (
            capo_cloudwatchomni.types.space_data_access_role_configuration.serialize_cbor(
                value["space_data_access_role_configuration"]
            )
        )
    if "agent_core_evaluation_role_configuration" in value:
        import capo_cloudwatchomni.types.agent_core_evaluation_role_configuration

        out["agentCoreEvaluationRoleConfiguration"] = (
            capo_cloudwatchomni.types.agent_core_evaluation_role_configuration.serialize_cbor(
                value["agent_core_evaluation_role_configuration"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> CreateProvisioningRolesForOrganizationInput:
    out: CreateProvisioningRolesForOrganizationInput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("targetAccountId") is not None:
        out["target_account_id"] = data["targetAccountId"]
    else:
        out["target_account_id"] = ""
    if data.get("spaceDataAccessRoleConfiguration") is not None:
        import capo_cloudwatchomni.types.space_data_access_role_configuration

        out["space_data_access_role_configuration"] = (
            capo_cloudwatchomni.types.space_data_access_role_configuration.deserialize_cbor(
                data["spaceDataAccessRoleConfiguration"]
            )
        )
    if data.get("agentCoreEvaluationRoleConfiguration") is not None:
        import capo_cloudwatchomni.types.agent_core_evaluation_role_configuration

        out["agent_core_evaluation_role_configuration"] = (
            capo_cloudwatchomni.types.agent_core_evaluation_role_configuration.deserialize_cbor(
                data["agentCoreEvaluationRoleConfiguration"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
