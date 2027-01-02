"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Tasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.task

Tasks: TypeAlias = list["capo_customer_profiles.types.task.Task"]


# --- restJson1 ser/de ---
def _serialize_json(value: Tasks) -> list:
    import capo_customer_profiles.types.task

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.task._serialize_json(item))
    return out
