"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#CreateSystemTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_template_summary


class CreateSystemTemplateResponse(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.system_template_summary.SystemTemplateSummary"
    ]
    """<p>The summary object that describes the created system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSystemTemplateResponse:
    out: CreateSystemTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_template_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_template_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    return out
