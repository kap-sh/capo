"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelHandshakesTypeSort``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.program_management_account_type_sort
    import capo_partnercentral_channel.types.revoke_service_period_type_sort
    import capo_partnercentral_channel.types.start_service_period_type_sort


class ListChannelHandshakesTypeSortStartServicePeriodTypeSortMember(
    TypedDict, closed=True
):
    startServicePeriodTypeSort: "capo_partnercentral_channel.types.start_service_period_type_sort.StartServicePeriodTypeSort"


class ListChannelHandshakesTypeSortRevokeServicePeriodTypeSortMember(
    TypedDict, closed=True
):
    revokeServicePeriodTypeSort: "capo_partnercentral_channel.types.revoke_service_period_type_sort.RevokeServicePeriodTypeSort"


class ListChannelHandshakesTypeSortProgramManagementAccountTypeSortMember(
    TypedDict, closed=True
):
    programManagementAccountTypeSort: "capo_partnercentral_channel.types.program_management_account_type_sort.ProgramManagementAccountTypeSort"


ListChannelHandshakesTypeSort: TypeAlias = (
    ListChannelHandshakesTypeSortStartServicePeriodTypeSortMember
    | ListChannelHandshakesTypeSortRevokeServicePeriodTypeSortMember
    | ListChannelHandshakesTypeSortProgramManagementAccountTypeSortMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListChannelHandshakesTypeSort) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListChannelHandshakesTypeSort: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "startServicePeriodTypeSort" in value:
        import capo_partnercentral_channel.types.start_service_period_type_sort

        return {
            "startServicePeriodTypeSort": capo_partnercentral_channel.types.start_service_period_type_sort._serialize_aws_json_1_0(
                value["startServicePeriodTypeSort"]
            )
        }
    elif "revokeServicePeriodTypeSort" in value:
        import capo_partnercentral_channel.types.revoke_service_period_type_sort

        return {
            "revokeServicePeriodTypeSort": capo_partnercentral_channel.types.revoke_service_period_type_sort._serialize_aws_json_1_0(
                value["revokeServicePeriodTypeSort"]
            )
        }
    elif "programManagementAccountTypeSort" in value:
        import capo_partnercentral_channel.types.program_management_account_type_sort

        return {
            "programManagementAccountTypeSort": capo_partnercentral_channel.types.program_management_account_type_sort._serialize_aws_json_1_0(
                value["programManagementAccountTypeSort"]
            )
        }
    else:
        raise SerializationError("ListChannelHandshakesTypeSort: no variant present")
