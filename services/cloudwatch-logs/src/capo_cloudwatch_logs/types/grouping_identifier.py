"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GroupingIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.grouping_identifier_key
    import capo_cloudwatch_logs.types.grouping_identifier_value


class GroupingIdentifier(TypedDict, closed=True):
    key: NotRequired[
        "capo_cloudwatch_logs.types.grouping_identifier_key.GroupingIdentifierKey"
    ]
    """<p>The key that identifies the grouping characteristic. The format of the key uses dot notation. Examples are, <code>dataSource.Name</code>, <code>dataSource.Type</code>, and <code>dataSource.Format</code>.</p>"""
    value: NotRequired[
        "capo_cloudwatch_logs.types.grouping_identifier_value.GroupingIdentifierValue"
    ]
    """<p>The value associated with the grouping characteristic. Examples are <code>amazon_vpc</code>, <code>flow</code>, and <code>OCSF</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GroupingIdentifier:
    out: GroupingIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
