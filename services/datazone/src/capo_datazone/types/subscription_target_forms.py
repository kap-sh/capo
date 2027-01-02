"""Generated from Smithy shape ``com.amazonaws.datazone#SubscriptionTargetForms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.subscription_target_form

SubscriptionTargetForms: TypeAlias = list[
    "capo_datazone.types.subscription_target_form.SubscriptionTargetForm"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionTargetForms) -> list:
    import capo_datazone.types.subscription_target_form

    out: list = []
    for item in value:
        out.append(capo_datazone.types.subscription_target_form._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SubscriptionTargetForms:
    import capo_datazone.types.subscription_target_form

    out: SubscriptionTargetForms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.subscription_target_form._deserialize_json(item))
    return out
