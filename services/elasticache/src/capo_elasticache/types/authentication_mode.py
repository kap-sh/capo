"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthenticationMode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.input_authentication_type
    import capo_elasticache.types.password_list_input


class AuthenticationMode(TypedDict, closed=True):
    type: NotRequired[
        "capo_elasticache.types.input_authentication_type.InputAuthenticationType"
    ]
    """<p>Specifies the authentication type. Possible options are IAM authentication, password and no password.</p>"""
    passwords: NotRequired[
        "capo_elasticache.types.password_list_input.PasswordListInput"
    ]
    """<p>Specifies the passwords to use for authentication if <code>Type</code> is set to <code>password</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AuthenticationMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_elasticache.types.input_authentication_type

        capo_elasticache.types.input_authentication_type._serialize_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "passwords" in value:
        import capo_elasticache.types.password_list_input

        capo_elasticache.types.password_list_input._serialize_query(
            value["passwords"], pairs, f"{key_prefix}Passwords"
        )
