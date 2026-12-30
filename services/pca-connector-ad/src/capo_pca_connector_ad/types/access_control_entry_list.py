"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#AccessControlEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.access_control_entry_summary

AccessControlEntryList: TypeAlias = list[
    "capo_pca_connector_ad.types.access_control_entry_summary.AccessControlEntrySummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AccessControlEntryList:
    import capo_pca_connector_ad.types.access_control_entry_summary

    out: AccessControlEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_ad.types.access_control_entry_summary.deserialize_json(
                item
            )
        )
    return out
