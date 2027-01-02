"""Generated from Smithy shape ``com.amazonaws.endusermessaging#RegistrationAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.registration_association_summary

RegistrationAssociationSummaryList: TypeAlias = list[
    "capo_endusermessaging.types.registration_association_summary.RegistrationAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RegistrationAssociationSummaryList:
    import capo_endusermessaging.types.registration_association_summary

    out: RegistrationAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.registration_association_summary._deserialize_json(
                item
            )
        )
    return out
