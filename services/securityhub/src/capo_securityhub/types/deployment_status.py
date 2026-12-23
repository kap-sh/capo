"""Generated from Smithy shape ``com.amazonaws.securityhub#DeploymentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a provider deployment. Valid values are as follows:</p> <ul> <li> <p> <code>CAPABILITY_PROVISIONING_IN_PROGRESS</code> – The provider is provisioning the capability.</p> </li> <li> <p> <code>CAPABILITY_PROVISIONING_COMPLETED</code> – The provider completed the provisioning of the capability. Security Hub waits until the tenant is ready and the provider sends the required provider parameters. You can't start the deployment in this status.</p> </li> <li> <p> <code>CAPABILITY_PROVISIONING_FAILED</code> – The provisioning of the capability failed. <code>DeploymentStatusReason</code> describes the cause.</p> </li> <li> <p> <code>PENDING_DEPLOYMENT</code> – The tenant is ready and the provider sent the required provider parameters. You can start the deployment. If <code>AutoDeploymentMode</code> is <code>ENABLED</code>, Security Hub starts it for you.</p> </li> <li> <p> <code>DEPLOYING</code> – CloudFormation creates or updates the stack and the stack set.</p> </li> <li> <p> <code>DEPLOYED</code> – CloudFormation completed the stack, and no stack instance failed or was cancelled in the stack operations of the latest deployment attempt. A stack instance that a later operation repaired doesn't count as failed.</p> </li> <li> <p> <code>DEPLOY_FAILED</code> – The stack operation failed, or at least one stack instance failed or was cancelled. <code>DeploymentStatusReason</code> describes the cause, for example, <code>UPDATE_STACK SUCCEEDED, but 2 FAILED of 10 stack instances in StackSet</code> followed by the stack set name.</p> </li> <li> <p> <code>DELETING</code> – CloudFormation deletes the stack and the stack set.</p> </li> <li> <p> <code>DELETE_FAILED</code> – The deletion failed. You can delete the deployment again.</p> </li> <li> <p> <code>DELETED</code> – Security Hub deleted the deployment.</p> </li> </ul>"""
DeploymentStatus: TypeAlias = Literal[
    "CAPABILITY_PROVISIONING_IN_PROGRESS",
    "CAPABILITY_PROVISIONING_COMPLETED",
    "CAPABILITY_PROVISIONING_FAILED",
    "PENDING_DEPLOYMENT",
    "DEPLOYING",
    "DEPLOY_FAILED",
    "DEPLOYED",
    "DELETING",
    "DELETE_FAILED",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentStatus) -> str:
    return value


def deserialize_json(data: str) -> DeploymentStatus:
    return cast(DeploymentStatus, data)
