"""Generated from Smithy shape ``com.amazonaws.iot#MitigationActionIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_arn
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.timestamp


class MitigationActionIdentifier(TypedDict, closed=True):
    action_name: NotRequired[
        "capo_iot.types.mitigation_action_name.MitigationActionName"
    ]
    """<p>The friendly name of the mitigation action.</p>"""
    action_arn: NotRequired["capo_iot.types.mitigation_action_arn.MitigationActionArn"]
    """<p>The IAM role ARN used to apply this mitigation action.</p>"""
    creation_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date when this mitigation action was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MitigationActionIdentifier:
    out: MitigationActionIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("actionArn") is not None:
        out["action_arn"] = data["actionArn"]
    if data.get("creationDate") is not None:
        import capo_iot.types.timestamp

        out["creation_date"] = capo_iot.types.timestamp._deserialize_json(
            data["creationDate"]
        )
    return out
