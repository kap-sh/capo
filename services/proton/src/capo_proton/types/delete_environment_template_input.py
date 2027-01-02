"""Generated from Smithy shape ``com.amazonaws.proton#DeleteEnvironmentTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name


class DeleteEnvironmentTemplateInput(TypedDict, closed=True):
    name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the environment template to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteEnvironmentTemplateInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
