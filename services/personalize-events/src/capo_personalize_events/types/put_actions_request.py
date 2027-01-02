"""Generated from Smithy shape ``com.amazonaws.personalizeevents#PutActionsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize_events.types.action_list
    import capo_personalize_events.types.arn


class PutActionsRequest(TypedDict, closed=True):
    dataset_arn: "capo_personalize_events.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Actions dataset you are adding the action or actions to.</p>"""
    actions: "capo_personalize_events.types.action_list.ActionList"
    """<p>A list of action data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutActionsRequest) -> dict:
    out: dict = {}
    out["datasetArn"] = value["dataset_arn"]
    import capo_personalize_events.types.action_list

    out["actions"] = capo_personalize_events.types.action_list._serialize_json(
        value["actions"]
    )
    return out


def _redact_sensitive(value: PutActionsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "actions" in value:
        import capo_personalize_events.types.action_list

        out["actions"] = capo_personalize_events.types.action_list._redact_sensitive(
            value["actions"]
        )
    return out
