"""Generated from Smithy shape ``com.amazonaws.iot#PolicyDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.policy_document

PolicyDocuments: TypeAlias = list["capo_iot.types.policy_document.PolicyDocument"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyDocuments:
    return [item for item in data if item is not None]
