"""Generated from Smithy shape ``com.amazonaws.inspector2#ProjectCodeSecurityScanConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.project_continuous_integration_scan_configuration_list
    import capo_inspector2.types.project_periodic_scan_configuration_list


class ProjectCodeSecurityScanConfiguration(TypedDict, closed=True):
    periodic_scan_configurations: NotRequired[
        "capo_inspector2.types.project_periodic_scan_configuration_list.ProjectPeriodicScanConfigurationList"
    ]
    """<p>The periodic scan configurations applied to the project.</p>"""
    continuous_integration_scan_configurations: NotRequired[
        "capo_inspector2.types.project_continuous_integration_scan_configuration_list.ProjectContinuousIntegrationScanConfigurationList"
    ]
    """<p>The continuous integration scan configurations applied to the project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProjectCodeSecurityScanConfiguration:
    out: ProjectCodeSecurityScanConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("periodicScanConfigurations") is not None:
        import capo_inspector2.types.project_periodic_scan_configuration_list

        out["periodic_scan_configurations"] = (
            capo_inspector2.types.project_periodic_scan_configuration_list._deserialize_json(
                data["periodicScanConfigurations"]
            )
        )
    if data.get("continuousIntegrationScanConfigurations") is not None:
        import capo_inspector2.types.project_continuous_integration_scan_configuration_list

        out["continuous_integration_scan_configurations"] = (
            capo_inspector2.types.project_continuous_integration_scan_configuration_list._deserialize_json(
                data["continuousIntegrationScanConfigurations"]
            )
        )
    return out
