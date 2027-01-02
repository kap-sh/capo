"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DeploySystemInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.urn


class DeploySystemInstanceRequest(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the system instance. This value is returned by the <code>CreateSystemInstance</code> action.</p> <p>The ID should be in the following format.</p> <p> <code>urn:tdm:REGION/ACCOUNT ID/default:deployment:DEPLOYMENTNAME</code> </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploySystemInstanceRequest) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    return out
