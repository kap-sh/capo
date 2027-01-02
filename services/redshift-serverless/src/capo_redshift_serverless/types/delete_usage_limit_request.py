"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteUsageLimitRequest``."""

from typing_extensions import TypedDict


class DeleteUsageLimitRequest(TypedDict, closed=True):
    usage_limit_id: "str"
    """<p>The unique identifier of the usage limit to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteUsageLimitRequest) -> dict:
    out: dict = {}
    out["usageLimitId"] = value["usage_limit_id"]
    return out
