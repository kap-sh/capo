"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ServicePrincipalNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.service_principal_name_summary

ServicePrincipalNameList: TypeAlias = list[
    "capo_pca_connector_ad.types.service_principal_name_summary.ServicePrincipalNameSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServicePrincipalNameList:
    import capo_pca_connector_ad.types.service_principal_name_summary

    out: ServicePrincipalNameList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_ad.types.service_principal_name_summary._deserialize_json(
                item
            )
        )
    return out
