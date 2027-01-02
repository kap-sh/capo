"""Generated from Smithy shape ``com.amazonaws.rds#SwitchoverBlueGreenDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.blue_green_deployment_identifier
    import capo_rds.types.switchover_timeout


class SwitchoverBlueGreenDeploymentRequest(TypedDict, closed=True):
    blue_green_deployment_identifier: NotRequired[
        "capo_rds.types.blue_green_deployment_identifier.BlueGreenDeploymentIdentifier"
    ]
    """<p>The resource ID of the blue/green deployment.</p> <p>Constraints:</p> <ul> <li> <p>Must match an existing blue/green deployment resource ID.</p> </li> </ul>"""
    switchover_timeout: NotRequired[
        "capo_rds.types.switchover_timeout.SwitchoverTimeout"
    ]
    """<p>The amount of time, in seconds, for the switchover to complete.</p> <p>Default: 300</p> <p>If the switchover takes longer than the specified duration, then any changes are rolled back, and no changes are made to the environments.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SwitchoverBlueGreenDeploymentRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "blue_green_deployment_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}BlueGreenDeploymentIdentifier",
                str(value["blue_green_deployment_identifier"]),
            )
        )
    if "switchover_timeout" in value:
        pairs.append(
            (f"{key_prefix}SwitchoverTimeout", str(value["switchover_timeout"]))
        )
