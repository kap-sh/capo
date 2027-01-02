"""Generated from Smithy shape ``com.amazonaws.securityagent#UserConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.user_role


class UserConfig(TypedDict, closed=True):
    role: NotRequired["capo_securityagent.types.user_role.UserRole"]
    """<p>The role assigned to the user. Currently, only MEMBER is supported.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserConfig) -> dict:
    out: dict = {}
    if "role" in value:
        import capo_securityagent.types.user_role

        out["role"] = capo_securityagent.types.user_role._serialize_json(value["role"])
    return out


def _deserialize_json(data: dict) -> UserConfig:
    out: UserConfig = {}  # type: ignore[typeddict-item]
    if data.get("role") is not None:
        import capo_securityagent.types.user_role

        out["role"] = capo_securityagent.types.user_role._deserialize_json(data["role"])
    return out
