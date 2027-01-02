"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#DeleteModelManifestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.resource_name


class DeleteModelManifestRequest(TypedDict, closed=True):
    name: "capo_iotfleetwise.types.resource_name.resourceName"
    """<p> The name of the model manifest to delete. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteModelManifestRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
