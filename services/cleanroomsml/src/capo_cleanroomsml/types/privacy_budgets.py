"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#PrivacyBudgets``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanroomsml.errors import DeserializationError
from capo_cleanroomsml.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanroomsml.types.access_budgets


class PrivacyBudgetsAccessBudgetsMember(TypedDict, closed=True):
    accessBudgets: "capo_cleanroomsml.types.access_budgets.AccessBudgets"


PrivacyBudgets: TypeAlias = PrivacyBudgetsAccessBudgetsMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrivacyBudgets:
    if data.get("accessBudgets") is not None:
        import capo_cleanroomsml.types.access_budgets

        return {
            "accessBudgets": capo_cleanroomsml.types.access_budgets._deserialize_json(
                data["accessBudgets"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PrivacyBudgets: no recognized variant key")
