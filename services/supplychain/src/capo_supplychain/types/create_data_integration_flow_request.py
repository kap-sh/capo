"""Generated from Smithy shape ``com.amazonaws.supplychain#CreateDataIntegrationFlowRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_name
    import capo_supplychain.types.data_integration_flow_source_list
    import capo_supplychain.types.data_integration_flow_target
    import capo_supplychain.types.data_integration_flow_transformation
    import capo_supplychain.types.tag_map
    import capo_supplychain.types.uuid


class CreateDataIntegrationFlowRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The Amazon Web Services Supply Chain instance identifier.</p>"""
    name: "capo_supplychain.types.data_integration_flow_name.DataIntegrationFlowName"
    """<p>Name of the DataIntegrationFlow.</p>"""
    sources: "capo_supplychain.types.data_integration_flow_source_list.DataIntegrationFlowSourceList"
    """<p>The source configurations for DataIntegrationFlow.</p>"""
    transformation: "capo_supplychain.types.data_integration_flow_transformation.DataIntegrationFlowTransformation"
    """<p>The transformation configurations for DataIntegrationFlow.</p>"""
    target: (
        "capo_supplychain.types.data_integration_flow_target.DataIntegrationFlowTarget"
    )
    """<p>The target configurations for DataIntegrationFlow.</p>"""
    tags: NotRequired["capo_supplychain.types.tag_map.TagMap"]
    """<p>The tags of the DataIntegrationFlow to be created</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataIntegrationFlowRequest) -> dict:
    out: dict = {}
    import capo_supplychain.types.data_integration_flow_source_list

    out["sources"] = (
        capo_supplychain.types.data_integration_flow_source_list._serialize_json(
            value["sources"]
        )
    )
    import capo_supplychain.types.data_integration_flow_transformation

    out["transformation"] = (
        capo_supplychain.types.data_integration_flow_transformation._serialize_json(
            value["transformation"]
        )
    )
    import capo_supplychain.types.data_integration_flow_target

    out["target"] = capo_supplychain.types.data_integration_flow_target._serialize_json(
        value["target"]
    )
    if "tags" in value:
        import capo_supplychain.types.tag_map

        out["tags"] = capo_supplychain.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateDataIntegrationFlowRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "transformation" in value:
        import capo_supplychain.types.data_integration_flow_transformation

        out["transformation"] = (
            capo_supplychain.types.data_integration_flow_transformation._redact_sensitive(
                value["transformation"]
            )
        )
    return out
