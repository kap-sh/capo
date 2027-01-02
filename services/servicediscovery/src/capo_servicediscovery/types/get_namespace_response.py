"""Generated from Smithy shape ``com.amazonaws.servicediscovery#GetNamespaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.namespace


class GetNamespaceResponse(TypedDict, closed=True):
    namespace: NotRequired["capo_servicediscovery.types.namespace.Namespace"]
    """<p>A complex type that contains information about the specified namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetNamespaceResponse:
    out: GetNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Namespace") is not None:
        import capo_servicediscovery.types.namespace

        out["namespace"] = (
            capo_servicediscovery.types.namespace._deserialize_aws_json_1_1(
                data["Namespace"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetNamespaceResponse:
    out: GetNamespaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Namespace") is not None:
        import capo_servicediscovery.types.namespace

        out["namespace"] = capo_servicediscovery.types.namespace._deserialize_cbor(
            data["Namespace"]
        )
    return out
