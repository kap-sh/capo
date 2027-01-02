"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetTriggersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.trigger_list
    import capo_glue.types.trigger_name_list


class BatchGetTriggersResponse(TypedDict, closed=True):
    triggers: NotRequired["capo_glue.types.trigger_list.TriggerList"]
    """<p>A list of trigger definitions.</p>"""
    triggers_not_found: NotRequired["capo_glue.types.trigger_name_list.TriggerNameList"]
    """<p>A list of names of triggers not found.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetTriggersResponse:
    out: BatchGetTriggersResponse = {}  # type: ignore[typeddict-item]
    if data.get("Triggers") is not None:
        import capo_glue.types.trigger_list

        out["triggers"] = capo_glue.types.trigger_list._deserialize_aws_json_1_1(
            data["Triggers"]
        )
    if data.get("TriggersNotFound") is not None:
        import capo_glue.types.trigger_name_list

        out["triggers_not_found"] = (
            capo_glue.types.trigger_name_list._deserialize_aws_json_1_1(
                data["TriggersNotFound"]
            )
        )
    return out
