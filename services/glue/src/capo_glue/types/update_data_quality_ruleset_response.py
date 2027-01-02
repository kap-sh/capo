"""Generated from Smithy shape ``com.amazonaws.glue#UpdateDataQualityRulesetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_string
    import capo_glue.types.description_string
    import capo_glue.types.name_string


class UpdateDataQualityRulesetResponse(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the data quality ruleset.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the ruleset.</p>"""
    ruleset: NotRequired[
        "capo_glue.types.data_quality_ruleset_string.DataQualityRulesetString"
    ]
    """<p>A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateDataQualityRulesetResponse:
    out: UpdateDataQualityRulesetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Ruleset") is not None:
        out["ruleset"] = data["Ruleset"]
    return out
