"""Generated from Smithy shape ``com.amazonaws.assurance#S3ConnectionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.source_uri


class S3ConnectionKey(TypedDict, closed=True):
    source_uri: "capo_assurance.types.source_uri.SourceUri"
    """<p>The Amazon S3 URI of the connection. To find it, call <code>ListEnvironmentConnections</code> and read <code>s3.sourceUri</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: S3ConnectionKey) -> dict:
    out: dict = {}
    out["sourceUri"] = value["source_uri"]
    return out


def deserialize_cbor(data: dict) -> S3ConnectionKey:
    out: S3ConnectionKey = {}  # type: ignore[typeddict-item]
    if data.get("sourceUri") is not None:
        out["source_uri"] = data["sourceUri"]
    else:
        out["source_uri"] = ""
    return out
