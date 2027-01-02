"""Generated from Smithy shape ``com.amazonaws.proton#GetServiceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name


class GetServiceInput(TypedDict, closed=True):
    name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service that you want to get the detailed data for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetServiceInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
