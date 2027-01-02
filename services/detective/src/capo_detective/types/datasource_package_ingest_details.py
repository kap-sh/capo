"""Generated from Smithy shape ``com.amazonaws.detective#DatasourcePackageIngestDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.datasource_package
    import capo_detective.types.datasource_package_ingest_detail

DatasourcePackageIngestDetails: TypeAlias = dict[
    "capo_detective.types.datasource_package.DatasourcePackage",
    "capo_detective.types.datasource_package_ingest_detail.DatasourcePackageIngestDetail",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatasourcePackageIngestDetails:
    out: DatasourcePackageIngestDetails = {}
    for key, value in data.items():
        import capo_detective.types.datasource_package

        if value is None:
            continue
        import capo_detective.types.datasource_package_ingest_detail

        out[capo_detective.types.datasource_package._deserialize_json(key)] = (
            capo_detective.types.datasource_package_ingest_detail._deserialize_json(
                value
            )
        )
    return out
