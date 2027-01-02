"""Generated from Smithy shape ``com.amazonaws.glue#UpdateTriggerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.trigger


class UpdateTriggerResponse(TypedDict, closed=True):
    trigger: NotRequired["capo_glue.types.trigger.Trigger"]
    """<p>The resulting trigger definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateTriggerResponse:
    out: UpdateTriggerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Trigger") is not None:
        import capo_glue.types.trigger

        out["trigger"] = capo_glue.types.trigger._deserialize_aws_json_1_1(
            data["Trigger"]
        )
    return out
