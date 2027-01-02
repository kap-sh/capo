"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ApplicationProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.application_provider

ApplicationProviderList: TypeAlias = list[
    "capo_sso_admin.types.application_provider.ApplicationProvider"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationProviderList:
    import capo_sso_admin.types.application_provider

    out: ApplicationProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.application_provider._deserialize_aws_json_1_1(item)
        )
    return out
