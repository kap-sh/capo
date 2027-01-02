"""Generated from Smithy shape ``com.amazonaws.kiroadmin#OIDCClaimKeys``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.claim_key


class OIDCClaimKeys(TypedDict, closed=True):
    token_id_claim_key: "capo_kiro_admin.types.claim_key.ClaimKey"
    """The name of the claim that holds the token's unique ID."""
    user_id_claim_key: "capo_kiro_admin.types.claim_key.ClaimKey"
    """The name of the claim that holds the user's ID, such as `sub`."""
    app_claim_key: "capo_kiro_admin.types.claim_key.ClaimKey"
    """The name of the claim that holds the application's client ID. Must be `aud`."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OIDCClaimKeys) -> dict:
    out: dict = {}
    out["tokenIdClaimKey"] = value["token_id_claim_key"]
    out["userIdClaimKey"] = value["user_id_claim_key"]
    out["appClaimKey"] = value["app_claim_key"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OIDCClaimKeys) -> dict:
    out: dict = {}
    out["tokenIdClaimKey"] = value["token_id_claim_key"]
    out["userIdClaimKey"] = value["user_id_claim_key"]
    out["appClaimKey"] = value["app_claim_key"]
    return out


def _redact_sensitive(value: OIDCClaimKeys) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token_id_claim_key" in value:
        out["token_id_claim_key"] = "*** Sensitive Data Redacted ***"
    if "user_id_claim_key" in value:
        out["user_id_claim_key"] = "*** Sensitive Data Redacted ***"
    if "app_claim_key" in value:
        out["app_claim_key"] = "*** Sensitive Data Redacted ***"
    return out
