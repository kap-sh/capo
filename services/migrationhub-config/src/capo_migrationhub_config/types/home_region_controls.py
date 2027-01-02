"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#HomeRegionControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhub_config.types.home_region_control

HomeRegionControls: TypeAlias = list[
    "capo_migrationhub_config.types.home_region_control.HomeRegionControl"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HomeRegionControls:
    import capo_migrationhub_config.types.home_region_control

    out: HomeRegionControls = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhub_config.types.home_region_control._deserialize_aws_json_1_1(
                item
            )
        )
    return out
