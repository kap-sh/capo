"""Generated from Smithy shape ``com.amazonaws.interconnect#DeleteConnectionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_interconnect.types.connection


class DeleteConnectionResponse(TypedDict, closed=True):
    connection: "capo_interconnect.types.connection.Connection"
    """<p>The <a>Connection</a> object that has been marked for deletion.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteConnectionResponse:
    out: DeleteConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("connection") is not None:
        import capo_interconnect.types.connection

        out["connection"] = (
            capo_interconnect.types.connection._deserialize_aws_json_1_0(
                data["connection"]
            )
        )
    else:
        raise DeserializationError("DeleteConnectionResponse.connection required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteConnectionResponse:
    out: DeleteConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("connection") is not None:
        import capo_interconnect.types.connection

        out["connection"] = capo_interconnect.types.connection._deserialize_cbor(
            data["connection"]
        )
    else:
        raise DeserializationError("DeleteConnectionResponse.connection required")
    return out


def _redact_sensitive(value: DeleteConnectionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "connection" in value:
        import capo_interconnect.types.connection

        out["connection"] = capo_interconnect.types.connection._redact_sensitive(
            value["connection"]
        )
    return out
