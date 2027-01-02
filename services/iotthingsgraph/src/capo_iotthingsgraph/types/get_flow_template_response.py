"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#GetFlowTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_template_description


class GetFlowTemplateResponse(TypedDict, closed=True):
    description: NotRequired[
        "capo_iotthingsgraph.types.flow_template_description.FlowTemplateDescription"
    ]
    """<p>The object that describes the specified workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetFlowTemplateResponse:
    out: GetFlowTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        import capo_iotthingsgraph.types.flow_template_description

        out["description"] = (
            capo_iotthingsgraph.types.flow_template_description._deserialize_aws_json_1_1(
                data["description"]
            )
        )
    return out
