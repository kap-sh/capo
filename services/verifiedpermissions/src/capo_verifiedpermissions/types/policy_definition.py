"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#PolicyDefinition``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.static_policy_definition
    import capo_verifiedpermissions.types.template_linked_policy_definition


class PolicyDefinitionStaticMember(TypedDict, closed=True):
    static: (
        "capo_verifiedpermissions.types.static_policy_definition.StaticPolicyDefinition"
    )


class PolicyDefinitionTemplateLinkedMember(TypedDict, closed=True):
    templateLinked: "capo_verifiedpermissions.types.template_linked_policy_definition.TemplateLinkedPolicyDefinition"


PolicyDefinition: TypeAlias = (
    PolicyDefinitionStaticMember
    | PolicyDefinitionTemplateLinkedMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PolicyDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PolicyDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "static" in value:
        import capo_verifiedpermissions.types.static_policy_definition

        return {
            "static": capo_verifiedpermissions.types.static_policy_definition._serialize_aws_json_1_0(
                value["static"]
            )
        }
    elif "templateLinked" in value:
        import capo_verifiedpermissions.types.template_linked_policy_definition

        return {
            "templateLinked": capo_verifiedpermissions.types.template_linked_policy_definition._serialize_aws_json_1_0(
                value["templateLinked"]
            )
        }
    else:
        raise SerializationError("PolicyDefinition: no variant present")


def _redact_sensitive(value: PolicyDefinition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "static" in value:
        import capo_verifiedpermissions.types.static_policy_definition

        out["static"] = (
            capo_verifiedpermissions.types.static_policy_definition._redact_sensitive(
                value["static"]
            )
        )
    if "templateLinked" in value:
        import capo_verifiedpermissions.types.template_linked_policy_definition

        out["templateLinked"] = (
            capo_verifiedpermissions.types.template_linked_policy_definition._redact_sensitive(
                value["templateLinked"]
            )
        )
    return out
