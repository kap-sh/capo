"""Generated from Smithy shape ``com.amazonaws.account#DeleteMpaConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.requester_comment


class DeleteMpaConfigurationRequest(TypedDict, closed=True):
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start a new approval session. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>"""
    requester_comment: NotRequired[
        "capo_account.types.requester_comment.RequesterComment"
    ]
    """<p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're removing multi-party approval.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMpaConfigurationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "requester_comment" in value:
        out["RequesterComment"] = value["requester_comment"]
    return out


def deserialize_json(data: dict) -> DeleteMpaConfigurationRequest:
    out: DeleteMpaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("RequesterComment") is not None:
        out["requester_comment"] = data["RequesterComment"]
    return out


def redact_sensitive(value: DeleteMpaConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "requester_comment" in value:
        out["requester_comment"] = "*** Sensitive Data Redacted ***"
    return out
