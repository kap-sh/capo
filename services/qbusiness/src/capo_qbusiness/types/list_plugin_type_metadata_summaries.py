"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListPluginTypeMetadataSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin_type_metadata_summary

ListPluginTypeMetadataSummaries: TypeAlias = list[
    "capo_qbusiness.types.plugin_type_metadata_summary.PluginTypeMetadataSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListPluginTypeMetadataSummaries:
    import capo_qbusiness.types.plugin_type_metadata_summary

    out: ListPluginTypeMetadataSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qbusiness.types.plugin_type_metadata_summary._deserialize_json(item)
        )
    return out
