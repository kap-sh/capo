"""Generated from Smithy shape ``com.amazonaws.glue#DeleteRegistryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.registry_id


class DeleteRegistryInput(TypedDict, closed=True):
    registry_id: "capo_glue.types.registry_id.RegistryId"
    """<p>This is a wrapper structure that may contain the registry name and Amazon Resource Name (ARN).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteRegistryInput) -> dict:
    out: dict = {}
    import capo_glue.types.registry_id

    out["RegistryId"] = capo_glue.types.registry_id._serialize_aws_json_1_1(
        value["registry_id"]
    )
    return out
