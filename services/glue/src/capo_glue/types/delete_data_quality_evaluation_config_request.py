"""Generated from Smithy shape ``com.amazonaws.glue#DeleteDataQualityEvaluationConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class DeleteDataQualityEvaluationConfigRequest(TypedDict, closed=True):
    name: "capo_glue.types.name_string.NameString"
    """<p>The name of the data quality evaluation configuration to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDataQualityEvaluationConfigRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
