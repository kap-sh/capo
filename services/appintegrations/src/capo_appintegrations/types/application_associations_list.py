"""Generated from Smithy shape ``com.amazonaws.appintegrations#ApplicationAssociationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.application_association_summary

ApplicationAssociationsList: TypeAlias = list[
    "capo_appintegrations.types.application_association_summary.ApplicationAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ApplicationAssociationsList:
    import capo_appintegrations.types.application_association_summary

    out: ApplicationAssociationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appintegrations.types.application_association_summary._deserialize_json(
                item
            )
        )
    return out
