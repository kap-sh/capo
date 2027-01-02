"""Generated from Smithy shape ``com.amazonaws.continuum#CodeConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.code_scan_summary
    import capo_continuum.types.collector_details
    import capo_continuum.types.environment_configuration
    import capo_continuum.types.environment_source_configuration


class CodeConfigurationDetails(TypedDict, closed=True):
    collector_details: NotRequired[
        "capo_continuum.types.collector_details.CollectorDetails"
    ]
    """<p>Collector data access configuration returned for an environment.</p>"""
    source_configuration: NotRequired[
        "capo_continuum.types.environment_source_configuration.EnvironmentSourceConfiguration"
    ]
    """<p>GA source configuration for code and customer-authored context.</p>"""
    environment_configuration: NotRequired[
        "capo_continuum.types.environment_configuration.EnvironmentConfiguration"
    ]
    """<p>Environment-level operating policy.</p>"""
    latest_scan: NotRequired["capo_continuum.types.code_scan_summary.CodeScanSummary"]
    """<p>The latest Scan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeConfigurationDetails:
    out: CodeConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("collectorDetails") is not None:
        import capo_continuum.types.collector_details

        out["collector_details"] = (
            capo_continuum.types.collector_details._deserialize_json(
                data["collectorDetails"]
            )
        )
    if data.get("sourceConfiguration") is not None:
        import capo_continuum.types.environment_source_configuration

        out["source_configuration"] = (
            capo_continuum.types.environment_source_configuration._deserialize_json(
                data["sourceConfiguration"]
            )
        )
    if data.get("environmentConfiguration") is not None:
        import capo_continuum.types.environment_configuration

        out["environment_configuration"] = (
            capo_continuum.types.environment_configuration._deserialize_json(
                data["environmentConfiguration"]
            )
        )
    if data.get("latestScan") is not None:
        import capo_continuum.types.code_scan_summary

        out["latest_scan"] = capo_continuum.types.code_scan_summary._deserialize_json(
            data["latestScan"]
        )
    return out
