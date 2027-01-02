"""Generated from Smithy shape ``com.amazonaws.mediastore#PutContainerPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container_name
    import capo_mediastore.types.container_policy


class PutContainerPolicyInput(TypedDict, closed=True):
    container_name: "capo_mediastore.types.container_name.ContainerName"
    """<p>The name of the container.</p>"""
    policy: "capo_mediastore.types.container_policy.ContainerPolicy"
    """<p>The contents of the policy, which includes the following: </p> <ul> <li> <p>One <code>Version</code> tag</p> </li> <li> <p>One <code>Statement</code> tag that contains the standard tags for the policy.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutContainerPolicyInput) -> dict:
    out: dict = {}
    out["ContainerName"] = value["container_name"]
    out["Policy"] = value["policy"]
    return out
