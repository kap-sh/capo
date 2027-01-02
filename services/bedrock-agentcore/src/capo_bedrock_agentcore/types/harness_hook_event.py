"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessHookEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_hook_decision
    import capo_bedrock_agentcore.types.harness_hook_event_id
    import capo_bedrock_agentcore.types.harness_hook_event_type
    import capo_bedrock_agentcore.types.harness_hook_name


class HarnessHookEvent(TypedDict, closed=True):
    hook_event_id: (
        "capo_bedrock_agentcore.types.harness_hook_event_id.HarnessHookEventId"
    )
    """<p>The unique identifier for this hook event.</p>"""
    name: "capo_bedrock_agentcore.types.harness_hook_name.HarnessHookName"
    """<p>The name of the hook that ran.</p>"""
    type: "capo_bedrock_agentcore.types.harness_hook_event_type.HarnessHookEventType"
    """<p>The type of lifecycle hook event.</p>"""
    decision: NotRequired[
        "capo_bedrock_agentcore.types.harness_hook_decision.HarnessHookDecision"
    ]
    """<p>The decision applied to the hook event. This field is present only for blocking Lambda targets.</p>"""
    reason: NotRequired["str"]
    """<p>The optional reason for the applied decision.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HarnessHookEvent:
    out: HarnessHookEvent = {}  # type: ignore[typeddict-item]
    if data.get("hookEventId") is not None:
        out["hook_event_id"] = data["hookEventId"]
    else:
        out["hook_event_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("type") is not None:
        import capo_bedrock_agentcore.types.harness_hook_event_type

        out["type"] = (
            capo_bedrock_agentcore.types.harness_hook_event_type._deserialize_json(
                data["type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_bedrock_agentcore.types.harness_hook_event_type.HarnessHookEventType",
            "",
        )
    if data.get("decision") is not None:
        import capo_bedrock_agentcore.types.harness_hook_decision

        out["decision"] = (
            capo_bedrock_agentcore.types.harness_hook_decision._deserialize_json(
                data["decision"]
            )
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out


def _deserialize_event_json(message: Message) -> HarnessHookEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: HarnessHookEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
