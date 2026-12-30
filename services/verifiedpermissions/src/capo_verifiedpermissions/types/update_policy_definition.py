"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#UpdatePolicyDefinition``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.update_static_policy_definition


class UpdatePolicyDefinitionStaticMember(TypedDict, closed=True):
    static: "capo_verifiedpermissions.types.update_static_policy_definition.UpdateStaticPolicyDefinition"


UpdatePolicyDefinition: TypeAlias = (
    UpdatePolicyDefinitionStaticMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdatePolicyDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdatePolicyDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "static" in value:
        import capo_verifiedpermissions.types.update_static_policy_definition

        return {
            "static": capo_verifiedpermissions.types.update_static_policy_definition.serialize_aws_json_1_0(
                value["static"]
            )
        }
    else:
        raise SerializationError("UpdatePolicyDefinition: no variant present")


def redact_sensitive(value: UpdatePolicyDefinition) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "static" in value:
        import capo_verifiedpermissions.types.update_static_policy_definition

        out["static"] = (
            capo_verifiedpermissions.types.update_static_policy_definition.redact_sensitive(
                value["static"]
            )
        )
    return out
