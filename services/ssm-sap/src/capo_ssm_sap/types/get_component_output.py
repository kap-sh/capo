"""Generated from Smithy shape ``com.amazonaws.ssmsap#GetComponentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.component
    import capo_ssm_sap.types.tag_map


class GetComponentOutput(TypedDict, closed=True):
    component: NotRequired["capo_ssm_sap.types.component.Component"]
    """<p>The component of an application registered with AWS Systems Manager for SAP.</p>"""
    tags: NotRequired["capo_ssm_sap.types.tag_map.TagMap"]
    """<p>The tags of a component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetComponentOutput:
    out: GetComponentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Component") is not None:
        import capo_ssm_sap.types.component

        out["component"] = capo_ssm_sap.types.component._deserialize_json(
            data["Component"]
        )
    if data.get("Tags") is not None:
        import capo_ssm_sap.types.tag_map

        out["tags"] = capo_ssm_sap.types.tag_map._deserialize_json(data["Tags"])
    return out
