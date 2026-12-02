"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationNode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.node_type


class ObservationNode(TypedDict, closed=True):
    name: "str"
    """The display name of the affected node."""
    node_type: "capo_cloudwatchomni.types.node_type.NodeType"
    """Whether the affected node is a service, a resource, or a remote service."""
    account_id: "str"
    """The account that owns the affected node."""
    source_account_id: NotRequired["str"]
    """Account where the signal was detected (may differ for centralized monitoring)."""
    region: "str"
    """The region the affected node is in."""
    cloud_provider: "str"
    """The cloud provider hosting the affected node."""
    node_id: NotRequired["str"]
    """The context graph identifier of the affected node, when the observation resolved to a node already in the graph."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationNode) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_cloudwatchomni.types.node_type

    out["nodeType"] = capo_cloudwatchomni.types.node_type.serialize_cbor(
        value["node_type"]
    )
    out["accountId"] = value["account_id"]
    if "source_account_id" in value:
        out["sourceAccountId"] = value["source_account_id"]
    out["region"] = value["region"]
    out["cloudProvider"] = value["cloud_provider"]
    if "node_id" in value:
        out["nodeId"] = value["node_id"]
    return out


def deserialize_cbor(data: dict) -> ObservationNode:
    out: ObservationNode = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("nodeType") is not None:
        import capo_cloudwatchomni.types.node_type

        out["node_type"] = capo_cloudwatchomni.types.node_type.deserialize_cbor(
            data["nodeType"]
        )
    else:
        import typing

        out["node_type"] = typing.cast(
            "capo_cloudwatchomni.types.node_type.NodeType", ""
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("sourceAccountId") is not None:
        out["source_account_id"] = data["sourceAccountId"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    if data.get("cloudProvider") is not None:
        out["cloud_provider"] = data["cloudProvider"]
    else:
        out["cloud_provider"] = ""
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    return out
