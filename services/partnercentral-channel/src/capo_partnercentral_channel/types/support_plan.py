"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#SupportPlan``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.partner_led_support
    import capo_partnercentral_channel.types.resold_enterprise
    import capo_partnercentral_channel.types.resold_unified_operations


class SupportPlanResoldEnterpriseMember(TypedDict, closed=True):
    resoldEnterprise: (
        "capo_partnercentral_channel.types.resold_enterprise.ResoldEnterprise"
    )


class SupportPlanPartnerLedSupportMember(TypedDict, closed=True):
    partnerLedSupport: (
        "capo_partnercentral_channel.types.partner_led_support.PartnerLedSupport"
    )


class SupportPlanResoldUnifiedOperationsMember(TypedDict, closed=True):
    resoldUnifiedOperations: "capo_partnercentral_channel.types.resold_unified_operations.ResoldUnifiedOperations"


SupportPlan: TypeAlias = (
    SupportPlanResoldEnterpriseMember
    | SupportPlanPartnerLedSupportMember
    | SupportPlanResoldUnifiedOperationsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SupportPlan) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SupportPlan: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "resoldEnterprise" in value:
        import capo_partnercentral_channel.types.resold_enterprise

        return {
            "resoldEnterprise": capo_partnercentral_channel.types.resold_enterprise._serialize_aws_json_1_0(
                value["resoldEnterprise"]
            )
        }
    elif "partnerLedSupport" in value:
        import capo_partnercentral_channel.types.partner_led_support

        return {
            "partnerLedSupport": capo_partnercentral_channel.types.partner_led_support._serialize_aws_json_1_0(
                value["partnerLedSupport"]
            )
        }
    elif "resoldUnifiedOperations" in value:
        import capo_partnercentral_channel.types.resold_unified_operations

        return {
            "resoldUnifiedOperations": capo_partnercentral_channel.types.resold_unified_operations._serialize_aws_json_1_0(
                value["resoldUnifiedOperations"]
            )
        }
    else:
        raise SerializationError("SupportPlan: no variant present")
