"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#UpdateSystemTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.system_template_summary


class UpdateSystemTemplateResponse(TypedDict, closed=True):
    summary: NotRequired[
        "capo_iotthingsgraph.types.system_template_summary.SystemTemplateSummary"
    ]
    """<p>An object containing summary information about the updated system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSystemTemplateResponse:
    out: UpdateSystemTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("summary") is not None:
        import capo_iotthingsgraph.types.system_template_summary

        out["summary"] = (
            capo_iotthingsgraph.types.system_template_summary._deserialize_aws_json_1_1(
                data["summary"]
            )
        )
    return out
