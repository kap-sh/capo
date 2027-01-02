"""Generated from Smithy shape ``com.amazonaws.fms#BatchDisassociateResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.identifier
    import capo_fms.types.identifier_list


class BatchDisassociateResourceRequest(TypedDict, closed=True):
    resource_set_identifier: "capo_fms.types.identifier.Identifier"
    """<p>A unique identifier for the resource set, used in a request to refer to the resource set.</p>"""
    items: "capo_fms.types.identifier_list.IdentifierList"
    """<p>The uniform resource identifiers (URI) of resources that should be disassociated from the resource set. The URIs must be Amazon Resource Names (ARNs).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDisassociateResourceRequest) -> dict:
    out: dict = {}
    out["ResourceSetIdentifier"] = value["resource_set_identifier"]
    import capo_fms.types.identifier_list

    out["Items"] = capo_fms.types.identifier_list._serialize_aws_json_1_1(
        value["items"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchDisassociateResourceRequest) -> dict:
    out: dict = {}
    out["ResourceSetIdentifier"] = value["resource_set_identifier"]
    import capo_fms.types.identifier_list

    out["Items"] = capo_fms.types.identifier_list._serialize_cbor(value["items"])
    return out
