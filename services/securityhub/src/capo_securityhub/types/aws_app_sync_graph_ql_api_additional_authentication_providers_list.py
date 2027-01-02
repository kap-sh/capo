"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details

AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersList: TypeAlias = list[
    "capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details.AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersList,
) -> list:
    import capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersList:
    import capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details

    out: AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_app_sync_graph_ql_api_additional_authentication_providers_details._deserialize_json(
                item
            )
        )
    return out
