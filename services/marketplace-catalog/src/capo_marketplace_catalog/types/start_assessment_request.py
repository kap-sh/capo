"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#StartAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.catalog
    import capo_marketplace_catalog.types.client_request_token
    import capo_marketplace_catalog.types.control_input_list
    import capo_marketplace_catalog.types.framework_id
    import capo_marketplace_catalog.types.resource_id
    import capo_marketplace_catalog.types.tag_map


class StartAssessmentRequest(TypedDict, closed=True):
    catalog: "capo_marketplace_catalog.types.catalog.Catalog"
    """<p>The catalog related to the request. Fixed value: <code>AWSMarketplace</code> </p>"""
    client_token: NotRequired[
        "capo_marketplace_catalog.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique token to identify the request to ensure idempotency.</p>"""
    framework_id: "capo_marketplace_catalog.types.framework_id.FrameworkId"
    """<p>The unique identifier of the framework that defines the controls to run.</p>"""
    entity_id: "capo_marketplace_catalog.types.resource_id.ResourceId"
    """<p>The unique ID of the product entity to assess.</p>"""
    controls: NotRequired[
        "capo_marketplace_catalog.types.control_input_list.ControlInputList"
    ]
    """<p>The controls to provide input for. Every control in the framework is included in the assessment, and a control that you don't specify gets no input. You can specify 1–100 controls.</p>"""
    tags: NotRequired["capo_marketplace_catalog.types.tag_map.TagMap"]
    """<p>A map of tags to apply to the assessment when you create it. Each tag is a key-value pair. You can specify 1–200 tags.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartAssessmentRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["FrameworkId"] = value["framework_id"]
    out["EntityId"] = value["entity_id"]
    if "controls" in value:
        import capo_marketplace_catalog.types.control_input_list

        out["Controls"] = (
            capo_marketplace_catalog.types.control_input_list.serialize_json(
                value["controls"]
            )
        )
    if "tags" in value:
        import capo_marketplace_catalog.types.tag_map

        out["Tags"] = capo_marketplace_catalog.types.tag_map.serialize_json(
            value["tags"]
        )
    return out


def deserialize_json(data: dict) -> StartAssessmentRequest:
    out: StartAssessmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("FrameworkId") is not None:
        out["framework_id"] = data["FrameworkId"]
    else:
        out["framework_id"] = ""
    if data.get("EntityId") is not None:
        out["entity_id"] = data["EntityId"]
    else:
        out["entity_id"] = ""
    if data.get("Controls") is not None:
        import capo_marketplace_catalog.types.control_input_list

        out["controls"] = (
            capo_marketplace_catalog.types.control_input_list.deserialize_json(
                data["Controls"]
            )
        )
    if data.get("Tags") is not None:
        import capo_marketplace_catalog.types.tag_map

        out["tags"] = capo_marketplace_catalog.types.tag_map.deserialize_json(
            data["Tags"]
        )
    return out
