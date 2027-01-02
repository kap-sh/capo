"""Generated from Smithy shape ``com.amazonaws.pi#CreatePerformanceAnalysisReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.identifier_string
    import capo_pi.types.iso_timestamp
    import capo_pi.types.service_type
    import capo_pi.types.tag_list


class CreatePerformanceAnalysisReportRequest(TypedDict, closed=True):
    service_type: "capo_pi.types.service_type.ServiceType"
    """<p>The Amazon Web Services service for which Performance Insights will return metrics. Valid value is <code>RDS</code>.</p>"""
    identifier: "capo_pi.types.identifier_string.IdentifierString"
    """<p>An immutable, Amazon Web Services Region-unique identifier for a data source. Performance Insights gathers metrics from this data source.</p> <p>To use an Amazon RDS instance as a data source, you specify its <code>DbiResourceId</code> value. For example, specify <code>db-ADECBTYHKTSAUMUZQYPDS2GW4A</code>.</p>"""
    start_time: "capo_pi.types.iso_timestamp.ISOTimestamp"
    """<p>The start time defined for the analysis report.</p>"""
    end_time: NotRequired["capo_pi.types.iso_timestamp.ISOTimestamp"]
    """<p>The end time defined for the analysis report.</p>"""
    tags: NotRequired["capo_pi.types.tag_list.TagList"]
    """<p>The metadata assigned to the analysis report consisting of a key-value pair.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePerformanceAnalysisReportRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_aws_json_1_1(
        value["service_type"]
    )
    out["Identifier"] = value["identifier"]
    import capo_pi.types.iso_timestamp

    out["StartTime"] = capo_pi.types.iso_timestamp._serialize_aws_json_1_1(
        value["start_time"]
    )
    if "end_time" in value:
        import capo_pi.types.iso_timestamp

        out["EndTime"] = capo_pi.types.iso_timestamp._serialize_aws_json_1_1(
            value["end_time"]
        )
    if "tags" in value:
        import capo_pi.types.tag_list

        out["Tags"] = capo_pi.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreatePerformanceAnalysisReportRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_cbor(
        value["service_type"]
    )
    out["Identifier"] = value["identifier"]
    import capo_pi.types.iso_timestamp

    out["StartTime"] = capo_pi.types.iso_timestamp._serialize_cbor(value["start_time"])
    if "end_time" in value:
        import capo_pi.types.iso_timestamp

        out["EndTime"] = capo_pi.types.iso_timestamp._serialize_cbor(value["end_time"])
    if "tags" in value:
        import capo_pi.types.tag_list

        out["Tags"] = capo_pi.types.tag_list._serialize_cbor(value["tags"])
    return out
