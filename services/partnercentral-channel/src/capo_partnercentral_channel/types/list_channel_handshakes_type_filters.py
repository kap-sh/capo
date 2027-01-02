"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ListChannelHandshakesTypeFilters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_channel.errors import SerializationError
from capo_partnercentral_channel.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.program_management_account_type_filters
    import capo_partnercentral_channel.types.revoke_service_period_type_filters
    import capo_partnercentral_channel.types.start_service_period_type_filters


class ListChannelHandshakesTypeFiltersStartServicePeriodTypeFiltersMember(
    TypedDict, closed=True
):
    startServicePeriodTypeFilters: "capo_partnercentral_channel.types.start_service_period_type_filters.StartServicePeriodTypeFilters"


class ListChannelHandshakesTypeFiltersRevokeServicePeriodTypeFiltersMember(
    TypedDict, closed=True
):
    revokeServicePeriodTypeFilters: "capo_partnercentral_channel.types.revoke_service_period_type_filters.RevokeServicePeriodTypeFilters"


class ListChannelHandshakesTypeFiltersProgramManagementAccountTypeFiltersMember(
    TypedDict, closed=True
):
    programManagementAccountTypeFilters: "capo_partnercentral_channel.types.program_management_account_type_filters.ProgramManagementAccountTypeFilters"


ListChannelHandshakesTypeFilters: TypeAlias = (
    ListChannelHandshakesTypeFiltersStartServicePeriodTypeFiltersMember
    | ListChannelHandshakesTypeFiltersRevokeServicePeriodTypeFiltersMember
    | ListChannelHandshakesTypeFiltersProgramManagementAccountTypeFiltersMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListChannelHandshakesTypeFilters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListChannelHandshakesTypeFilters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "startServicePeriodTypeFilters" in value:
        import capo_partnercentral_channel.types.start_service_period_type_filters

        return {
            "startServicePeriodTypeFilters": capo_partnercentral_channel.types.start_service_period_type_filters._serialize_aws_json_1_0(
                value["startServicePeriodTypeFilters"]
            )
        }
    elif "revokeServicePeriodTypeFilters" in value:
        import capo_partnercentral_channel.types.revoke_service_period_type_filters

        return {
            "revokeServicePeriodTypeFilters": capo_partnercentral_channel.types.revoke_service_period_type_filters._serialize_aws_json_1_0(
                value["revokeServicePeriodTypeFilters"]
            )
        }
    elif "programManagementAccountTypeFilters" in value:
        import capo_partnercentral_channel.types.program_management_account_type_filters

        return {
            "programManagementAccountTypeFilters": capo_partnercentral_channel.types.program_management_account_type_filters._serialize_aws_json_1_0(
                value["programManagementAccountTypeFilters"]
            )
        }
    else:
        raise SerializationError("ListChannelHandshakesTypeFilters: no variant present")
