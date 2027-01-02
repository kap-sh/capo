"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileQueryResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile
    import capo_customer_profiles.types.profile_id
    import capo_customer_profiles.types.query_result


class ProfileQueryResult(TypedDict, closed=True):
    profile_id: "capo_customer_profiles.types.profile_id.ProfileId"
    """<p>The profile id the result belongs to.</p>"""
    query_result: "capo_customer_profiles.types.query_result.QueryResult"
    """<p>Describes whether the profile was absent or present in the segment.</p>"""
    profile: NotRequired["capo_customer_profiles.types.profile.Profile"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileQueryResult:
    out: ProfileQueryResult = {}  # type: ignore[typeddict-item]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    else:
        out["profile_id"] = ""
    if data.get("QueryResult") is not None:
        import capo_customer_profiles.types.query_result

        out["query_result"] = (
            capo_customer_profiles.types.query_result._deserialize_json(
                data["QueryResult"]
            )
        )
    else:
        import typing

        out["query_result"] = typing.cast(
            "capo_customer_profiles.types.query_result.QueryResult", ""
        )
    if data.get("Profile") is not None:
        import capo_customer_profiles.types.profile

        out["profile"] = capo_customer_profiles.types.profile._deserialize_json(
            data["Profile"]
        )
    return out


def _redact_sensitive(value: ProfileQueryResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "profile" in value:
        import capo_customer_profiles.types.profile

        out["profile"] = capo_customer_profiles.types.profile._redact_sensitive(
            value["profile"]
        )
    return out
