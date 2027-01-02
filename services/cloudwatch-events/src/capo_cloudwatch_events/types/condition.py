"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#Condition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.string


class Condition(TypedDict, closed=True):
    type: "capo_cloudwatch_events.types.string.String"
    """<p>Specifies the type of condition. Currently the only supported value is <code>StringEquals</code>.</p>"""
    key: "capo_cloudwatch_events.types.string.String"
    """<p>Specifies the key for the condition. Currently the only supported key is <code>aws:PrincipalOrgID</code>.</p>"""
    value: "capo_cloudwatch_events.types.string.String"
    """<p>Specifies the value for the key. Currently, this must be the ID of the organization.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Condition) -> dict:
    out: dict = {}
    out["Type"] = value["type"]
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out
