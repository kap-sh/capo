"""Generated from Smithy shape ``com.amazonaws.detective#DatasourcePackageIngestHistory``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.datasource_package
    import capo_detective.types.last_ingest_state_change_dates

DatasourcePackageIngestHistory: TypeAlias = dict[
    "capo_detective.types.datasource_package.DatasourcePackage",
    "capo_detective.types.last_ingest_state_change_dates.LastIngestStateChangeDates",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatasourcePackageIngestHistory:
    out: DatasourcePackageIngestHistory = {}
    for key, value in data.items():
        import capo_detective.types.datasource_package

        if value is None:
            continue
        import capo_detective.types.last_ingest_state_change_dates

        out[capo_detective.types.datasource_package._deserialize_json(key)] = (
            capo_detective.types.last_ingest_state_change_dates._deserialize_json(value)
        )
    return out
