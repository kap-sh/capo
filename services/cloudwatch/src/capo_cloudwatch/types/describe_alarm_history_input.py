"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DescribeAlarmHistoryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.alarm_name
    import capo_cloudwatch.types.alarm_types
    import capo_cloudwatch.types.contributor_id
    import capo_cloudwatch.types.history_item_type
    import capo_cloudwatch.types.max_records
    import capo_cloudwatch.types.next_token
    import capo_cloudwatch.types.scan_by
    import capo_cloudwatch.types.timestamp


class DescribeAlarmHistoryInput(TypedDict, closed=True):
    alarm_name: NotRequired["capo_cloudwatch.types.alarm_name.AlarmName"]
    """<p>The name of the alarm.</p>"""
    alarm_contributor_id: NotRequired[
        "capo_cloudwatch.types.contributor_id.ContributorId"
    ]
    """<p>The unique identifier of a specific alarm contributor to filter the alarm history results.</p>"""
    alarm_types: NotRequired["capo_cloudwatch.types.alarm_types.AlarmTypes"]
    """<p>Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log alarms. If you omit this parameter, only metric alarms are returned.</p>"""
    history_item_type: NotRequired[
        "capo_cloudwatch.types.history_item_type.HistoryItemType"
    ]
    """<p>The type of alarm histories to retrieve.</p>"""
    start_date: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The starting date to retrieve alarm history.</p>"""
    end_date: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The ending date to retrieve alarm history.</p>"""
    max_records: NotRequired["capo_cloudwatch.types.max_records.MaxRecords"]
    """<p>The maximum number of alarm history records to retrieve.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token returned by a previous call to indicate that there is more data available.</p>"""
    scan_by: NotRequired["capo_cloudwatch.types.scan_by.ScanBy"]
    """<p>Specified whether to return the newest or oldest alarm history first. Specify <code>TimestampDescending</code> to have the newest event history returned first, and specify <code>TimestampAscending</code> to have the oldest history returned first.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeAlarmHistoryInput) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    if "alarm_contributor_id" in value:
        out["AlarmContributorId"] = value["alarm_contributor_id"]
    if "alarm_types" in value:
        import capo_cloudwatch.types.alarm_types

        out["AlarmTypes"] = capo_cloudwatch.types.alarm_types._serialize_aws_json_1_0(
            value["alarm_types"]
        )
    if "history_item_type" in value:
        import capo_cloudwatch.types.history_item_type

        out["HistoryItemType"] = (
            capo_cloudwatch.types.history_item_type._serialize_aws_json_1_0(
                value["history_item_type"]
            )
        )
    if "start_date" in value:
        import capo_cloudwatch.types.timestamp

        out["StartDate"] = capo_cloudwatch.types.timestamp._serialize_aws_json_1_0(
            value["start_date"]
        )
    if "end_date" in value:
        import capo_cloudwatch.types.timestamp

        out["EndDate"] = capo_cloudwatch.types.timestamp._serialize_aws_json_1_0(
            value["end_date"]
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "scan_by" in value:
        import capo_cloudwatch.types.scan_by

        out["ScanBy"] = capo_cloudwatch.types.scan_by._serialize_aws_json_1_0(
            value["scan_by"]
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeAlarmHistoryInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "alarm_name" in value:
        pairs.append((f"{key_prefix}AlarmName", str(value["alarm_name"])))
    if "alarm_contributor_id" in value:
        pairs.append(
            (f"{key_prefix}AlarmContributorId", str(value["alarm_contributor_id"]))
        )
    if "alarm_types" in value:
        import capo_cloudwatch.types.alarm_types

        capo_cloudwatch.types.alarm_types._serialize_query(
            value["alarm_types"], pairs, f"{key_prefix}AlarmTypes"
        )
    if "history_item_type" in value:
        import capo_cloudwatch.types.history_item_type

        capo_cloudwatch.types.history_item_type._serialize_query(
            value["history_item_type"], pairs, f"{key_prefix}HistoryItemType"
        )
    if "start_date" in value:
        import capo_cloudwatch.types.timestamp

        capo_cloudwatch.types.timestamp._serialize_query(
            value["start_date"], pairs, f"{key_prefix}StartDate"
        )
    if "end_date" in value:
        import capo_cloudwatch.types.timestamp

        capo_cloudwatch.types.timestamp._serialize_query(
            value["end_date"], pairs, f"{key_prefix}EndDate"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "scan_by" in value:
        import capo_cloudwatch.types.scan_by

        capo_cloudwatch.types.scan_by._serialize_query(
            value["scan_by"], pairs, f"{key_prefix}ScanBy"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAlarmHistoryInput) -> dict:
    out: dict = {}
    if "alarm_name" in value:
        out["AlarmName"] = value["alarm_name"]
    if "alarm_contributor_id" in value:
        out["AlarmContributorId"] = value["alarm_contributor_id"]
    if "alarm_types" in value:
        import capo_cloudwatch.types.alarm_types

        out["AlarmTypes"] = capo_cloudwatch.types.alarm_types._serialize_cbor(
            value["alarm_types"]
        )
    if "history_item_type" in value:
        import capo_cloudwatch.types.history_item_type

        out["HistoryItemType"] = (
            capo_cloudwatch.types.history_item_type._serialize_cbor(
                value["history_item_type"]
            )
        )
    if "start_date" in value:
        import capo_cloudwatch.types.timestamp

        out["StartDate"] = capo_cloudwatch.types.timestamp._serialize_cbor(
            value["start_date"]
        )
    if "end_date" in value:
        import capo_cloudwatch.types.timestamp

        out["EndDate"] = capo_cloudwatch.types.timestamp._serialize_cbor(
            value["end_date"]
        )
    if "max_records" in value:
        out["MaxRecords"] = value["max_records"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "scan_by" in value:
        import capo_cloudwatch.types.scan_by

        out["ScanBy"] = capo_cloudwatch.types.scan_by._serialize_cbor(value["scan_by"])
    return out
