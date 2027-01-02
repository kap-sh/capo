"""Generated from Smithy shape ``com.amazonaws.continuum#EnvironmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_network_configuration
    import capo_continuum.types.focus_mode
    import capo_continuum.types.issue_budget
    import capo_continuum.types.patch_creation_policy
    import capo_continuum.types.scan_frequency


class EnvironmentConfiguration(TypedDict, closed=True):
    network: NotRequired[
        "capo_continuum.types.environment_network_configuration.EnvironmentNetworkConfiguration"
    ]
    """<p>Network policy for agent execution.</p>"""
    scan_frequency: NotRequired["capo_continuum.types.scan_frequency.ScanFrequency"]
    """<p>The scan Frequency.</p>"""
    patch_creation_policy: NotRequired[
        "capo_continuum.types.patch_creation_policy.PatchCreationPolicy"
    ]
    """<p>The patch Creation Policy.</p>"""
    focus_mode: NotRequired["capo_continuum.types.focus_mode.FocusMode"]
    """<p>Which findings Continuum pursues, by the severity reported when the finding is created. Defaults to COMPREHENSIVE.</p>"""
    issue_budget: NotRequired["capo_continuum.types.issue_budget.IssueBudget"]
    """<p>Caps the new issues each scan may start. Absent, or maxIssuesPerScan 0, means no cap. A change takes effect at the next scan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentConfiguration) -> dict:
    out: dict = {}
    if "network" in value:
        import capo_continuum.types.environment_network_configuration

        out["network"] = (
            capo_continuum.types.environment_network_configuration._serialize_json(
                value["network"]
            )
        )
    if "scan_frequency" in value:
        out["scanFrequency"] = value["scan_frequency"]
    if "patch_creation_policy" in value:
        import capo_continuum.types.patch_creation_policy

        out["patchCreationPolicy"] = (
            capo_continuum.types.patch_creation_policy._serialize_json(
                value["patch_creation_policy"]
            )
        )
    if "focus_mode" in value:
        import capo_continuum.types.focus_mode

        out["focusMode"] = capo_continuum.types.focus_mode._serialize_json(
            value["focus_mode"]
        )
    if "issue_budget" in value:
        import capo_continuum.types.issue_budget

        out["issueBudget"] = capo_continuum.types.issue_budget._serialize_json(
            value["issue_budget"]
        )
    return out


def _deserialize_json(data: dict) -> EnvironmentConfiguration:
    out: EnvironmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("network") is not None:
        import capo_continuum.types.environment_network_configuration

        out["network"] = (
            capo_continuum.types.environment_network_configuration._deserialize_json(
                data["network"]
            )
        )
    if data.get("scanFrequency") is not None:
        out["scan_frequency"] = data["scanFrequency"]
    if data.get("patchCreationPolicy") is not None:
        import capo_continuum.types.patch_creation_policy

        out["patch_creation_policy"] = (
            capo_continuum.types.patch_creation_policy._deserialize_json(
                data["patchCreationPolicy"]
            )
        )
    if data.get("focusMode") is not None:
        import capo_continuum.types.focus_mode

        out["focus_mode"] = capo_continuum.types.focus_mode._deserialize_json(
            data["focusMode"]
        )
    if data.get("issueBudget") is not None:
        import capo_continuum.types.issue_budget

        out["issue_budget"] = capo_continuum.types.issue_budget._deserialize_json(
            data["issueBudget"]
        )
    return out
