"""Generated from Smithy shape ``com.amazonaws.kiroadmin#User``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_id
    import capo_kiro_admin.types.name
    import capo_kiro_admin.types.user_name


class User(TypedDict, closed=True):
    user_id: "capo_kiro_admin.types.external_id.ExternalId"
    """The user's ID in your external identity provider."""
    name: NotRequired["capo_kiro_admin.types.user_name.UserName"]
    """The user name that identifies the user in the external identity provider."""
    full_name: NotRequired["capo_kiro_admin.types.name.Name"]
    """The user's full name."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("fullName") is not None:
        import capo_kiro_admin.types.name

        out["full_name"] = capo_kiro_admin.types.name._deserialize_aws_json_1_0(
            data["fullName"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("fullName") is not None:
        import capo_kiro_admin.types.name

        out["full_name"] = capo_kiro_admin.types.name._deserialize_cbor(
            data["fullName"]
        )
    return out


def _redact_sensitive(value: User) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "full_name" in value:
        import capo_kiro_admin.types.name

        out["full_name"] = capo_kiro_admin.types.name._redact_sensitive(
            value["full_name"]
        )
    return out
