"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

DeploymentStatusReasonCode: TypeAlias = Literal[
    "INTERNAL_SERVICE_ERROR",
    "BUILD_FAILED",
    "BUILD_TIMEOUT",
    "OUTPUT_DIRECTORY_NOT_FOUND",
    "GIT_CLONE_FAILED",
    "SOURCE_DOWNLOAD_FAILED",
    "CONFIG_RETRIEVAL_FAILED",
    "BINDING_RESOLUTION_FAILED",
    "RESOURCE_DELETED",
    "COLLAPSED",
    "AT_ACCOUNT_CONCURRENCY_LIMIT",
    "OTHER_DEPLOYMENT_IN_PROGRESS",
    "MIGRATION_FAILED",
    "BRANCH_LIMIT_EXCEEDED",
    "PUBLISHABLE_KEY_LIMIT_EXCEEDED",
    "ROLE_NOT_ASSUMABLE",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentStatusReasonCode) -> str:
    return value


def deserialize_json(data: str) -> DeploymentStatusReasonCode:
    return cast(DeploymentStatusReasonCode, data)
