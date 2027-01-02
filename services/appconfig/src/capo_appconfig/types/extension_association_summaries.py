"""Generated from Smithy shape ``com.amazonaws.appconfig#ExtensionAssociationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.extension_association_summary

ExtensionAssociationSummaries: TypeAlias = list[
    "capo_appconfig.types.extension_association_summary.ExtensionAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExtensionAssociationSummaries:
    import capo_appconfig.types.extension_association_summary

    out: ExtensionAssociationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appconfig.types.extension_association_summary._deserialize_json(item)
        )
    return out
