"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#DirectoryRegistrationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.directory_registration_summary

DirectoryRegistrationList: TypeAlias = list[
    "capo_pca_connector_ad.types.directory_registration_summary.DirectoryRegistrationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DirectoryRegistrationList:
    import capo_pca_connector_ad.types.directory_registration_summary

    out: DirectoryRegistrationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_ad.types.directory_registration_summary._deserialize_json(
                item
            )
        )
    return out
