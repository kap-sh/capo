"""Generated from Smithy shape ``com.amazonaws.inspector2#ProjectPeriodicScanConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.project_periodic_scan_configuration

ProjectPeriodicScanConfigurationList: TypeAlias = list[
    "capo_inspector2.types.project_periodic_scan_configuration.ProjectPeriodicScanConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProjectPeriodicScanConfigurationList:
    import capo_inspector2.types.project_periodic_scan_configuration

    out: ProjectPeriodicScanConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.project_periodic_scan_configuration._deserialize_json(
                item
            )
        )
    return out
