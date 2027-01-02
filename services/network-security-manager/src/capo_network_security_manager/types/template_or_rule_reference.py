"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#TemplateOrRuleReference``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_network_security_manager.errors import (
    SerializationError,
)
from capo_network_security_manager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_network_security_manager.types.rule_identifier
    import capo_network_security_manager.types.template_identifier


class TemplateOrRuleReferenceTemplateIdentifierMember(TypedDict, closed=True):
    templateIdentifier: (
        "capo_network_security_manager.types.template_identifier.TemplateIdentifier"
    )


class TemplateOrRuleReferenceRuleIdentifierMember(TypedDict, closed=True):
    ruleIdentifier: "capo_network_security_manager.types.rule_identifier.RuleIdentifier"


TemplateOrRuleReference: TypeAlias = (
    TemplateOrRuleReferenceTemplateIdentifierMember
    | TemplateOrRuleReferenceRuleIdentifierMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateOrRuleReference) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TemplateOrRuleReference: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "templateIdentifier" in value:
        return {"templateIdentifier": value["templateIdentifier"]}
    elif "ruleIdentifier" in value:
        return {"ruleIdentifier": value["ruleIdentifier"]}
    else:
        raise SerializationError("TemplateOrRuleReference: no variant present")
