"""Generated from Smithy shape ``com.amazonaws.autoscaling#DescribeAccountSettingsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.ascii_string_max_len255
    import capo_auto_scaling.types.max_records
    import capo_auto_scaling.types.xml_string


class DescribeAccountSettingsType(TypedDict, closed=True):
    name: NotRequired[
        "capo_auto_scaling.types.ascii_string_max_len255.AsciiStringMaxLen255"
    ]
    """<p> The name of the account setting to describe. If you omit this parameter, all account settings are described. </p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p> The token for the next set of items to return. (You received this token from a previous call.) </p>"""
    max_records: NotRequired["capo_auto_scaling.types.max_records.MaxRecords"]
    """<p> The maximum number of items to return with this call. The default value is <code>50</code> and the maximum value is <code>100</code>. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeAccountSettingsType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
