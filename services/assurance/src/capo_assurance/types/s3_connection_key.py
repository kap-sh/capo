"""Generated from Smithy shape ``com.amazonaws.assurance#S3ConnectionKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.source_uri


class S3ConnectionKey(TypedDict, closed=True):
    source_uri: "capo_assurance.types.source_uri.SourceUri"
    """<p>The Amazon S3 URI of the connection. To find it, call <code>ListEnvironmentConnections</code> and read <code>s3.sourceUri</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: S3ConnectionKey) -> dict:
    out: dict = {}
    out["sourceUri"] = value["source_uri"]
    return out
