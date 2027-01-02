"""Generated from Smithy shape ``com.amazonaws.glue#GetTriggersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.trigger_list


class GetTriggersResponse(TypedDict, closed=True):
    triggers: NotRequired["capo_glue.types.trigger_list.TriggerList"]
    """<p>A list of triggers for the specified job.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all the requested triggers have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTriggersResponse:
    out: GetTriggersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Triggers") is not None:
        import capo_glue.types.trigger_list

        out["triggers"] = capo_glue.types.trigger_list._deserialize_aws_json_1_1(
            data["Triggers"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
