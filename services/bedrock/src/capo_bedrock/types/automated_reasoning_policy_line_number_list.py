"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyLineNumberList``."""

from typing import TypeAlias

AutomatedReasoningPolicyLineNumberList: TypeAlias = list["int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyLineNumberList:
    return [item for item in data if item is not None]
