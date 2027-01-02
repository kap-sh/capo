"""Generated from Smithy shape ``com.amazonaws.mediastore#GetLifecyclePolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container_name


class GetLifecyclePolicyInput(TypedDict, closed=True):
    container_name: "capo_mediastore.types.container_name.ContainerName"
    """<p>The name of the container that the object lifecycle policy is assigned to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetLifecyclePolicyInput) -> dict:
    out: dict = {}
    out["ContainerName"] = value["container_name"]
    return out
