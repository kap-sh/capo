"""Generated from Smithy shape ``com.amazonaws.mediastore#StopAccessLoggingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container_name


class StopAccessLoggingInput(TypedDict, closed=True):
    container_name: "capo_mediastore.types.container_name.ContainerName"
    """<p>The name of the container that you want to stop access logging on.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopAccessLoggingInput) -> dict:
    out: dict = {}
    out["ContainerName"] = value["container_name"]
    return out
