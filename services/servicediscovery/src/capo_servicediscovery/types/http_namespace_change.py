"""Generated from Smithy shape ``com.amazonaws.servicediscovery#HttpNamespaceChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.resource_description


class HttpNamespaceChange(TypedDict, closed=True):
    description: "capo_servicediscovery.types.resource_description.ResourceDescription"
    """<p>An updated description for the HTTP namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HttpNamespaceChange) -> dict:
    out: dict = {}
    out["Description"] = value["description"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HttpNamespaceChange) -> dict:
    out: dict = {}
    out["Description"] = value["description"]
    return out
