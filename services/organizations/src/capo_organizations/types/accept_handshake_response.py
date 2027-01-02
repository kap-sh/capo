"""Generated from Smithy shape ``com.amazonaws.organizations#AcceptHandshakeResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.handshake


class AcceptHandshakeResponse(TypedDict, closed=True):
    handshake: NotRequired["capo_organizations.types.handshake.Handshake"]
    """<p>A <code>Handshake</code> object. Contains details for the handshake.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcceptHandshakeResponse:
    out: AcceptHandshakeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Handshake") is not None:
        import capo_organizations.types.handshake

        out["handshake"] = capo_organizations.types.handshake._deserialize_aws_json_1_1(
            data["Handshake"]
        )
    return out


def _redact_sensitive(value: AcceptHandshakeResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "handshake" in value:
        import capo_organizations.types.handshake

        out["handshake"] = capo_organizations.types.handshake._redact_sensitive(
            value["handshake"]
        )
    return out
