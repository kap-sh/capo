"""Generated from Smithy shape ``com.amazonaws.lightsail#DeleteKnownHostKeysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class DeleteKnownHostKeysRequest(TypedDict, closed=True):
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the instance for which you want to reset the host key or certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteKnownHostKeysRequest) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    return out
