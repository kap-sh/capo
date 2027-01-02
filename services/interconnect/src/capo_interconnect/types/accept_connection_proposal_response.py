"""Generated from Smithy shape ``com.amazonaws.interconnect#AcceptConnectionProposalResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.connection


class AcceptConnectionProposalResponse(TypedDict, closed=True):
    connection: NotRequired["capo_interconnect.types.connection.Connection"]
    """<p>The created <a>Connection</a> object.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AcceptConnectionProposalResponse:
    out: AcceptConnectionProposalResponse = {}  # type: ignore[typeddict-item]
    if data.get("connection") is not None:
        import capo_interconnect.types.connection

        out["connection"] = (
            capo_interconnect.types.connection._deserialize_aws_json_1_0(
                data["connection"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AcceptConnectionProposalResponse:
    out: AcceptConnectionProposalResponse = {}  # type: ignore[typeddict-item]
    if data.get("connection") is not None:
        import capo_interconnect.types.connection

        out["connection"] = capo_interconnect.types.connection._deserialize_cbor(
            data["connection"]
        )
    return out


def _redact_sensitive(value: AcceptConnectionProposalResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connection" in value:
        import capo_interconnect.types.connection

        out["connection"] = capo_interconnect.types.connection._redact_sensitive(
            value["connection"]
        )
    return out
