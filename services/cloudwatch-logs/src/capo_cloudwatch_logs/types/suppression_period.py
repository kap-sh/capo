"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#SuppressionPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.integer
    import capo_cloudwatch_logs.types.suppression_unit


class SuppressionPeriod(TypedDict, closed=True):
    value: "capo_cloudwatch_logs.types.integer.Integer"
    """<p>Specifies the number of seconds, minutes or hours to suppress this anomaly. There is no maximum.</p>"""
    suppression_unit: NotRequired[
        "capo_cloudwatch_logs.types.suppression_unit.SuppressionUnit"
    ]
    """<p>Specifies whether the value of <code>value</code> is in seconds, minutes, or hours.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuppressionPeriod) -> dict:
    out: dict = {}
    out["value"] = value.get("value", 0)
    if "suppression_unit" in value:
        import capo_cloudwatch_logs.types.suppression_unit

        out["suppressionUnit"] = (
            capo_cloudwatch_logs.types.suppression_unit._serialize_aws_json_1_1(
                value["suppression_unit"]
            )
        )
    return out
