"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateUserMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.access_string
    import capo_elasticache.types.authentication_mode
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.engine_type
    import capo_elasticache.types.password_list_input
    import capo_elasticache.types.tag_list
    import capo_elasticache.types.user_id
    import capo_elasticache.types.user_name


class CreateUserMessage(TypedDict, closed=True):
    user_id: NotRequired["capo_elasticache.types.user_id.UserId"]
    """<p>The ID of the user. This value is stored as a lowercase string.</p>"""
    user_name: NotRequired["capo_elasticache.types.user_name.UserName"]
    """<p>The username of the user.</p>"""
    engine: NotRequired["capo_elasticache.types.engine_type.EngineType"]
    """<p>The options are valkey or redis. </p>"""
    passwords: NotRequired[
        "capo_elasticache.types.password_list_input.PasswordListInput"
    ]
    """<p>Passwords used for this user. You can create up to two passwords for each user.</p>"""
    access_string: NotRequired["capo_elasticache.types.access_string.AccessString"]
    """<p>Access permissions string used for this user.</p>"""
    no_password_required: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>Indicates a password is not required for this user.</p>"""
    tags: NotRequired["capo_elasticache.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted.</p>"""
    authentication_mode: NotRequired[
        "capo_elasticache.types.authentication_mode.AuthenticationMode"
    ]
    """<p>Specifies how to authenticate the user.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateUserMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "user_id" in value:
        pairs.append((f"{key_prefix}UserId", str(value["user_id"])))
    if "user_name" in value:
        pairs.append((f"{key_prefix}UserName", str(value["user_name"])))
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "passwords" in value:
        import capo_elasticache.types.password_list_input

        capo_elasticache.types.password_list_input._serialize_query(
            value["passwords"], pairs, f"{key_prefix}Passwords"
        )
    if "access_string" in value:
        pairs.append((f"{key_prefix}AccessString", str(value["access_string"])))
    if "no_password_required" in value:
        pairs.append(
            (
                f"{key_prefix}NoPasswordRequired",
                "true" if value["no_password_required"] else "false",
            )
        )
    if "tags" in value:
        import capo_elasticache.types.tag_list

        capo_elasticache.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "authentication_mode" in value:
        import capo_elasticache.types.authentication_mode

        capo_elasticache.types.authentication_mode._serialize_query(
            value["authentication_mode"], pairs, f"{key_prefix}AuthenticationMode"
        )
