"""Generated from Smithy shape ``com.amazonaws.glue#UpdateTriggerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string
    import capo_glue.types.trigger_update


class UpdateTriggerRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the trigger to update.</p>"""
    trigger_update: "capo_glue.types.trigger_update.TriggerUpdate"
    """<p>The new values with which to update the trigger.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateTriggerRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_glue.types.trigger_update

    out["TriggerUpdate"] = capo_glue.types.trigger_update._serialize_aws_json_1_1(
        value["trigger_update"]
    )
    return out
