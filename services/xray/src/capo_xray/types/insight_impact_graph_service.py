"""Generated from Smithy shape ``com.amazonaws.xray#InsightImpactGraphService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.insight_impact_graph_edge_list
    import capo_xray.types.nullable_integer
    import capo_xray.types.service_names
    import capo_xray.types.string


class InsightImpactGraphService(TypedDict, closed=True):
    reference_id: NotRequired["capo_xray.types.nullable_integer.NullableInteger"]
    """<p>Identifier for the service. Unique within the service map.</p>"""
    type: NotRequired["capo_xray.types.string.String"]
    """<p>Identifier for the service. Unique within the service map.</p> <ul> <li> <p>Amazon Web Services Resource - The type of an Amazon Web Services resource. For example, AWS::EC2::Instance for an application running on Amazon EC2 or AWS::DynamoDB::Table for an Amazon DynamoDB table that the application used. </p> </li> <li> <p>Amazon Web Services Service - The type of an Amazon Web Services service. For example, AWS::DynamoDB for downstream calls to Amazon DynamoDB that didn't target a specific table. </p> </li> <li> <p>Amazon Web Services Service - The type of an Amazon Web Services service. For example, AWS::DynamoDB for downstream calls to Amazon DynamoDB that didn't target a specific table. </p> </li> <li> <p>remote - A downstream service of indeterminate type.</p> </li> </ul>"""
    name: NotRequired["capo_xray.types.string.String"]
    """<p>The canonical name of the service.</p>"""
    names: NotRequired["capo_xray.types.service_names.ServiceNames"]
    """<p>A list of names for the service, including the canonical name.</p>"""
    account_id: NotRequired["capo_xray.types.string.String"]
    """<p>Identifier of the Amazon Web Services account in which the service runs.</p>"""
    edges: NotRequired[
        "capo_xray.types.insight_impact_graph_edge_list.InsightImpactGraphEdgeList"
    ]
    """<p>Connections to downstream services.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightImpactGraphService:
    out: InsightImpactGraphService = {}  # type: ignore[typeddict-item]
    if data.get("ReferenceId") is not None:
        out["reference_id"] = data["ReferenceId"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Names") is not None:
        import capo_xray.types.service_names

        out["names"] = capo_xray.types.service_names._deserialize_json(data["Names"])
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Edges") is not None:
        import capo_xray.types.insight_impact_graph_edge_list

        out["edges"] = capo_xray.types.insight_impact_graph_edge_list._deserialize_json(
            data["Edges"]
        )
    return out
