"""Generated from Smithy shape ``com.amazonaws.securityhub#StartConfigurationPolicyAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.target


class StartConfigurationPolicyAssociationRequest(TypedDict, closed=True):
    configuration_policy_identifier: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Amazon Resource Name (ARN) of a configuration policy, the universally unique identifier (UUID) of a configuration policy, or a value of <code>SELF_MANAGED_SECURITY_HUB</code> for a self-managed configuration. </p>"""
    target: NotRequired["capo_securityhub.types.target.Target"]
    """<p> The identifier of the target account, organizational unit, or the root to associate with the specified configuration. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartConfigurationPolicyAssociationRequest) -> dict:
    out: dict = {}
    if "configuration_policy_identifier" in value:
        out["ConfigurationPolicyIdentifier"] = value["configuration_policy_identifier"]
    if "target" in value:
        import capo_securityhub.types.target

        out["Target"] = capo_securityhub.types.target._serialize_json(value["target"])
    return out
