"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyUserMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.access_string
    import capo_elasticache.types.authentication_mode
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.password_list_input
    import capo_elasticache.types.user_id


class ModifyUserMessage(TypedDict, closed=True):
    user_id: NotRequired["capo_elasticache.types.user_id.UserId"]
    """<p>The ID of the user.</p>"""
    access_string: NotRequired["capo_elasticache.types.access_string.AccessString"]
    """<p>Access permissions string used for this user.</p>"""
    append_access_string: NotRequired[
        "capo_elasticache.types.access_string.AccessString"
    ]
    """<p>Adds additional user permissions to the access string.</p>"""
    passwords: NotRequired[
        "capo_elasticache.types.password_list_input.PasswordListInput"
    ]
    """<p>The passwords belonging to the user. You are allowed up to two.</p>"""
    no_password_required: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates no password is required for the user.</p>"""
    authentication_mode: NotRequired[
        "capo_elasticache.types.authentication_mode.AuthenticationMode"
    ]
    """<p>Specifies how to authenticate the user.</p>"""
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>Modifies the engine listed for a user. The options are valkey or redis.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyUserMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_id" in value:
        pairs.append((f"{key_prefix}UserId", str(value["user_id"])))
    if "access_string" in value:
        pairs.append((f"{key_prefix}AccessString", str(value["access_string"])))
    if "append_access_string" in value:
        pairs.append(
            (f"{key_prefix}AppendAccessString", str(value["append_access_string"]))
        )
    if "passwords" in value:
        import capo_elasticache.types.password_list_input

        capo_elasticache.types.password_list_input._serialize_query(
            value["passwords"], pairs, f"{key_prefix}Passwords"
        )
    if "no_password_required" in value:
        pairs.append(
            (
                f"{key_prefix}NoPasswordRequired",
                "true" if value["no_password_required"] else "false",
            )
        )
    if "authentication_mode" in value:
        import capo_elasticache.types.authentication_mode

        capo_elasticache.types.authentication_mode._serialize_query(
            value["authentication_mode"], pairs, f"{key_prefix}AuthenticationMode"
        )
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
