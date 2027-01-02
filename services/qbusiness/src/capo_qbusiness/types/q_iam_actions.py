"""Generated from Smithy shape ``com.amazonaws.qbusiness#QIamActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.q_iam_action

QIamActions: TypeAlias = list["capo_qbusiness.types.q_iam_action.QIamAction"]


# --- restJson1 ser/de ---
def _serialize_json(value: QIamActions) -> list:
    return list(value)
