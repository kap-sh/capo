"""Generated from Smithy shape ``com.amazonaws.workspaces#StartAgenticAccountSetupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.idempotency_token


class StartAgenticAccountSetupRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_workspaces.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to make the request idempotent. A new token starts setup only when the status is <code>NOT_SET_UP</code> or <code>SETUP_FAILED</code>; otherwise the current setup is returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartAgenticAccountSetupRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartAgenticAccountSetupRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
