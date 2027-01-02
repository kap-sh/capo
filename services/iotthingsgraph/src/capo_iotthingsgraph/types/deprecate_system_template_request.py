"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#DeprecateSystemTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.urn


class DeprecateSystemTemplateRequest(TypedDict, closed=True):
    id: "capo_iotthingsgraph.types.urn.Urn"
    """<p>The ID of the system to delete.</p> <p>The ID should be in the following format.</p> <p> <code>urn:tdm:REGION/ACCOUNT ID/default:system:SYSTEMNAME</code> </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeprecateSystemTemplateRequest) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out
