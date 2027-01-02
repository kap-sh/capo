"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#CreateFlowTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_template_summary


class CreateFlowTemplateResponse(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.flow_template_summary.FlowTemplateSummary"
    ]
    """<p>The summary object that describes the created workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateFlowTemplateResponse:
    out: CreateFlowTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.flow_template_summary

        out["summary"] = (
            capo_iotthingsgraph.types.flow_template_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    return out
