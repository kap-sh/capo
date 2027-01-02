"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AuthenticationMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.authentication_method_item

AuthenticationMethods: TypeAlias = list[
    "capo_sso_admin.types.authentication_method_item.AuthenticationMethodItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AuthenticationMethods:
    import capo_sso_admin.types.authentication_method_item

    out: AuthenticationMethods = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sso_admin.types.authentication_method_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
