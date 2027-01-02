"""Generated from Smithy shape ``com.amazonaws.connecthealth#UserContext``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.provider_role
    import capo_connecthealth.types.sensitive_non_empty_string
    import capo_connecthealth.types.specialty


class UserContext(TypedDict, closed=True):
    role: "capo_connecthealth.types.provider_role.ProviderRole"
    """<p/>"""
    user_id: (
        "capo_connecthealth.types.sensitive_non_empty_string.SensitiveNonEmptyString"
    )
    """<p>Unique identifier of the user</p>"""
    specialty: NotRequired["capo_connecthealth.types.specialty.Specialty"]
    """<p/>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserContext) -> dict:
    out: dict = {}
    import capo_connecthealth.types.provider_role

    out["role"] = capo_connecthealth.types.provider_role._serialize_json(value["role"])
    out["userId"] = value["user_id"]
    if "specialty" in value:
        import capo_connecthealth.types.specialty

        out["specialty"] = capo_connecthealth.types.specialty._serialize_json(
            value["specialty"]
        )
    return out


def _deserialize_json(data: dict) -> UserContext:
    out: UserContext = {}  # type: ignore[typeddict-item]
    if data.get("role") is not None:
        import capo_connecthealth.types.provider_role

        out["role"] = capo_connecthealth.types.provider_role._deserialize_json(
            data["role"]
        )
    else:
        import typing

        out["role"] = typing.cast(
            "capo_connecthealth.types.provider_role.ProviderRole", ""
        )
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("specialty") is not None:
        import capo_connecthealth.types.specialty

        out["specialty"] = capo_connecthealth.types.specialty._deserialize_json(
            data["specialty"]
        )
    return out


def _redact_sensitive(value: UserContext) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_id" in value:
        out["user_id"] = "*** Sensitive Data Redacted ***"
    return out
