"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Name``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.family_name
    import capo_kiro_admin.types.given_name


class Name(TypedDict, closed=True):
    family_name: NotRequired["capo_kiro_admin.types.family_name.FamilyName"]
    """The user's family name."""
    given_name: NotRequired["capo_kiro_admin.types.given_name.GivenName"]
    """The user's given name."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Name:
    out: Name = {}  # type: ignore[typeddict-item]
    if data.get("familyName") is not None:
        out["family_name"] = data["familyName"]
    if data.get("givenName") is not None:
        out["given_name"] = data["givenName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Name:
    out: Name = {}  # type: ignore[typeddict-item]
    if data.get("familyName") is not None:
        out["family_name"] = data["familyName"]
    if data.get("givenName") is not None:
        out["given_name"] = data["givenName"]
    return out


def _redact_sensitive(value: Name) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "family_name" in value:
        out["family_name"] = "*** Sensitive Data Redacted ***"
    if "given_name" in value:
        out["given_name"] = "*** Sensitive Data Redacted ***"
    return out
