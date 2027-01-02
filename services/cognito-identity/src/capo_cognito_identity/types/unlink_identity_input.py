"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#UnlinkIdentityInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_id
    import capo_cognito_identity.types.logins_list
    import capo_cognito_identity.types.logins_map


class UnlinkIdentityInput(TypedDict, closed=True):
    identity_id: "capo_cognito_identity.types.identity_id.IdentityId"
    """<p>A unique identifier in the format REGION:GUID.</p>"""
    logins: "capo_cognito_identity.types.logins_map.LoginsMap"
    """<p>A set of optional name-value pairs that map provider names to provider tokens.</p>"""
    logins_to_remove: "capo_cognito_identity.types.logins_list.LoginsList"
    """<p>Provider names to unlink from this identity.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UnlinkIdentityInput) -> dict:
    out: dict = {}
    out["IdentityId"] = value["identity_id"]
    import capo_cognito_identity.types.logins_map

    out["Logins"] = capo_cognito_identity.types.logins_map._serialize_aws_json_1_1(
        value["logins"]
    )
    import capo_cognito_identity.types.logins_list

    out["LoginsToRemove"] = (
        capo_cognito_identity.types.logins_list._serialize_aws_json_1_1(
            value["logins_to_remove"]
        )
    )
    return out


def _redact_sensitive(value: UnlinkIdentityInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "logins" in value:
        import capo_cognito_identity.types.logins_map

        out["logins"] = capo_cognito_identity.types.logins_map._redact_sensitive(
            value["logins"]
        )
    return out
