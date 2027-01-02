"""Generated from Smithy shape ``com.amazonaws.ssmsap#ComponentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_id
    import capo_ssm_sap.types.component_id
    import capo_ssm_sap.types.component_type
    import capo_ssm_sap.types.ssm_sap_arn
    import capo_ssm_sap.types.tag_map


class ComponentSummary(TypedDict, closed=True):
    application_id: NotRequired["capo_ssm_sap.types.application_id.ApplicationId"]
    """<p>The ID of the application.</p>"""
    component_id: NotRequired["capo_ssm_sap.types.component_id.ComponentId"]
    """<p>The ID of the component.</p>"""
    component_type: NotRequired["capo_ssm_sap.types.component_type.ComponentType"]
    """<p>The type of the component.</p>"""
    tags: NotRequired["capo_ssm_sap.types.tag_map.TagMap"]
    """<p>The tags of the component.</p>"""
    arn: NotRequired["capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"]
    """<p>The Amazon Resource Name (ARN) of the component summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComponentSummary:
    out: ComponentSummary = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("ComponentId") is not None:
        out["component_id"] = data["ComponentId"]
    if data.get("ComponentType") is not None:
        import capo_ssm_sap.types.component_type

        out["component_type"] = capo_ssm_sap.types.component_type._deserialize_json(
            data["ComponentType"]
        )
    if data.get("Tags") is not None:
        import capo_ssm_sap.types.tag_map

        out["tags"] = capo_ssm_sap.types.tag_map._deserialize_json(data["Tags"])
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
