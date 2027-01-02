"""Generated from Smithy shape ``com.amazonaws.memorydb#AuthenticationMode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.input_authentication_type
    import capo_memorydb.types.password_list_input


class AuthenticationMode(TypedDict, closed=True):
    type: NotRequired[
        "capo_memorydb.types.input_authentication_type.InputAuthenticationType"
    ]
    """<p>Indicates whether the user requires a password to authenticate. All newly-created users require a password.</p>"""
    passwords: NotRequired["capo_memorydb.types.password_list_input.PasswordListInput"]
    """<p>The password(s) used for authentication</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuthenticationMode) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_memorydb.types.input_authentication_type

        out["Type"] = (
            capo_memorydb.types.input_authentication_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "passwords" in value:
        import capo_memorydb.types.password_list_input

        out["Passwords"] = (
            capo_memorydb.types.password_list_input._serialize_aws_json_1_1(
                value["passwords"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AuthenticationMode) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_memorydb.types.input_authentication_type

        out["Type"] = capo_memorydb.types.input_authentication_type._serialize_cbor(
            value["type"]
        )
    if "passwords" in value:
        import capo_memorydb.types.password_list_input

        out["Passwords"] = capo_memorydb.types.password_list_input._serialize_cbor(
            value["passwords"]
        )
    return out
