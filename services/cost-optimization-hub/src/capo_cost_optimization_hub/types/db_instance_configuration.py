"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#DbInstanceConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class DbInstanceConfiguration(TypedDict, closed=True):
    db_instance_class: NotRequired["str"]
    """<p>The DB instance class of the DB instance.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DbInstanceConfiguration:
    out: DbInstanceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("dbInstanceClass") is not None:
        out["db_instance_class"] = data["dbInstanceClass"]
    return out
