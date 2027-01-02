"""Generated from Smithy shape ``com.amazonaws.glue#ListTriggersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.trigger_name_list


class ListTriggersResponse(TypedDict, closed=True):
    trigger_names: NotRequired["capo_glue.types.trigger_name_list.TriggerNameList"]
    """<p>The names of all triggers in the account, or the triggers with the specified tags.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if the returned list does not contain the last metric available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTriggersResponse:
    out: ListTriggersResponse = {}  # type: ignore[typeddict-item]
    if data.get("TriggerNames") is not None:
        import capo_glue.types.trigger_name_list

        out["trigger_names"] = (
            capo_glue.types.trigger_name_list._deserialize_aws_json_1_1(
                data["TriggerNames"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
