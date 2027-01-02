"""Generated from Smithy shape ``com.amazonaws.finspace#KxDeploymentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_deployment_strategy


class KxDeploymentConfiguration(TypedDict, closed=True):
    deployment_strategy: (
        "capo_finspace.types.kx_deployment_strategy.KxDeploymentStrategy"
    )
    """<p> The type of deployment that you want on a cluster. </p> <ul> <li> <p>ROLLING – This options updates the cluster by stopping the exiting q process and starting a new q process with updated configuration.</p> </li> <li> <p>NO_RESTART – This option updates the cluster without stopping the running q process. It is only available for <code>HDB</code> type cluster. This option is quicker as it reduces the turn around time to update configuration on a cluster. </p> <p>With this deployment mode, you cannot update the <code>initializationScript</code> and <code>commandLineArguments</code> parameters.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KxDeploymentConfiguration) -> dict:
    out: dict = {}
    import capo_finspace.types.kx_deployment_strategy

    out["deploymentStrategy"] = (
        capo_finspace.types.kx_deployment_strategy._serialize_json(
            value["deployment_strategy"]
        )
    )
    return out
