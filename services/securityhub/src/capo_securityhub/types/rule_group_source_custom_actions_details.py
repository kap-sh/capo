"""Generated from Smithy shape ``com.amazonaws.securityhub#RuleGroupSourceCustomActionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.stateless_custom_action_definition


class RuleGroupSourceCustomActionsDetails(TypedDict, closed=True):
    action_definition: NotRequired[
        "capo_securityhub.types.stateless_custom_action_definition.StatelessCustomActionDefinition"
    ]
    """<p>The definition of a custom action.</p>"""
    action_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A descriptive name of the custom action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleGroupSourceCustomActionsDetails) -> dict:
    out: dict = {}
    if "action_definition" in value:
        import capo_securityhub.types.stateless_custom_action_definition

        out["ActionDefinition"] = (
            capo_securityhub.types.stateless_custom_action_definition._serialize_json(
                value["action_definition"]
            )
        )
    if "action_name" in value:
        out["ActionName"] = value["action_name"]
    return out


def _deserialize_json(data: dict) -> RuleGroupSourceCustomActionsDetails:
    out: RuleGroupSourceCustomActionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("ActionDefinition") is not None:
        import capo_securityhub.types.stateless_custom_action_definition

        out["action_definition"] = (
            capo_securityhub.types.stateless_custom_action_definition._deserialize_json(
                data["ActionDefinition"]
            )
        )
    if data.get("ActionName") is not None:
        out["action_name"] = data["ActionName"]
    return out
