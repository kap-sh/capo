"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetAgentDownloadInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.agent_platform
    import capo_backup_external.types.appliance_arn


class GetAgentDownloadInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    platform: "capo_backup_external.types.agent_platform.AgentPlatform"
    """The platform and installation format for the agent download."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgentDownloadInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgentDownloadInput:
    out: GetAgentDownloadInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("Platform") is not None:
        import capo_backup_external.types.agent_platform

        out["platform"] = capo_backup_external.types.agent_platform.deserialize_json(
            data["Platform"]
        )
    else:
        import typing

        out["platform"] = typing.cast(
            "capo_backup_external.types.agent_platform.AgentPlatform", ""
        )
    return out
