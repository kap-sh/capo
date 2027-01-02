"""Generated from Smithy shape ``com.amazonaws.glue#UpdateRegistryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.registry_id


class UpdateRegistryInput(TypedDict, closed=True):
    registry_id: "capo_glue.types.registry_id.RegistryId"
    """<p>This is a wrapper structure that may contain the registry name and Amazon Resource Name (ARN).</p>"""
    description: "capo_glue.types.description_string.DescriptionString"
    """<p>A description of the registry. If description is not provided, this field will not be updated.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateRegistryInput) -> dict:
    out: dict = {}
    import capo_glue.types.registry_id

    out["RegistryId"] = capo_glue.types.registry_id._serialize_aws_json_1_1(
        value["registry_id"]
    )
    out["Description"] = value["description"]
    return out
