"""Generated from Smithy shape ``com.amazonaws.inspector2#ProjectContinuousIntegrationScanConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.continuous_integration_scan_event
    import capo_inspector2.types.rule_set_categories


class ProjectContinuousIntegrationScanConfiguration(TypedDict, closed=True):
    supported_event: NotRequired[
        "capo_inspector2.types.continuous_integration_scan_event.ContinuousIntegrationScanEvent"
    ]
    """<p>The repository event that triggers continuous integration scans for the project.</p>"""
    rule_set_categories: NotRequired[
        "capo_inspector2.types.rule_set_categories.RuleSetCategories"
    ]
    """<p>The categories of security rules applied during continuous integration scans for the project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProjectContinuousIntegrationScanConfiguration:
    out: ProjectContinuousIntegrationScanConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("supportedEvent") is not None:
        import capo_inspector2.types.continuous_integration_scan_event

        out["supported_event"] = (
            capo_inspector2.types.continuous_integration_scan_event._deserialize_json(
                data["supportedEvent"]
            )
        )
    if data.get("ruleSetCategories") is not None:
        import capo_inspector2.types.rule_set_categories

        out["rule_set_categories"] = (
            capo_inspector2.types.rule_set_categories._deserialize_json(
                data["ruleSetCategories"]
            )
        )
    return out
