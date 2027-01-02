"""Generated from Smithy shape ``com.amazonaws.context#WorkforceSignInConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.sign_in_url
    import capo_context.types.workforce_sign_in_status


class WorkforceSignInConfig(TypedDict, closed=True):
    status: NotRequired[
        "capo_context.types.workforce_sign_in_status.WorkforceSignInStatus"
    ]
    """<p>Whether workforce sign-in is on. Reads ENABLED while a <code>signInUrl</code> is stored, DISABLED otherwise. On Create, a config with a <code>signInUrl</code> defaults to ENABLED. On Update, DISABLED removes the stored <code>signInUrl</code>. ENABLED requires a <code>signInUrl</code>, supplied in the same request or already stored on the resource.</p>"""
    sign_in_url: NotRequired["capo_context.types.sign_in_url.SignInUrl"]
    """<p>The URL that starts a sign-in to your AWS application at the identity provider. For example, an Okta application link, a Microsoft Entra My Apps link, or an IAM Identity Center access portal URL. HTTPS only, a single line with no whitespace, 9 to 2048 characters. Sent alone, it replaces the stored URL and turns sign-in ENABLED. It cannot be sent together with <code>status</code> DISABLED in the same request.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkforceSignInConfig) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_context.types.workforce_sign_in_status

        out["status"] = capo_context.types.workforce_sign_in_status._serialize_cbor(
            value["status"]
        )
    if "sign_in_url" in value:
        out["signInUrl"] = value["sign_in_url"]
    return out


def _deserialize_cbor(data: dict) -> WorkforceSignInConfig:
    out: WorkforceSignInConfig = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_context.types.workforce_sign_in_status

        out["status"] = capo_context.types.workforce_sign_in_status._deserialize_cbor(
            data["status"]
        )
    if data.get("signInUrl") is not None:
        out["sign_in_url"] = data["signInUrl"]
    return out
