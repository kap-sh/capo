"""Generated from Smithy shape ``com.amazonaws.detective#DatasourcePackageIngestStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.datasource_package
    import capo_detective.types.datasource_package_ingest_state

DatasourcePackageIngestStates: TypeAlias = dict[
    "capo_detective.types.datasource_package.DatasourcePackage",
    "capo_detective.types.datasource_package_ingest_state.DatasourcePackageIngestState",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatasourcePackageIngestStates:
    out: DatasourcePackageIngestStates = {}
    for key, value in data.items():
        import capo_detective.types.datasource_package

        if value is None:
            continue
        import capo_detective.types.datasource_package_ingest_state

        out[capo_detective.types.datasource_package._deserialize_json(key)] = (
            capo_detective.types.datasource_package_ingest_state._deserialize_json(
                value
            )
        )
    return out
