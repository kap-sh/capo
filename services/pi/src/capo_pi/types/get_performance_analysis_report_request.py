"""Generated from Smithy shape ``com.amazonaws.pi#GetPerformanceAnalysisReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.accept_language
    import capo_pi.types.analysis_report_id
    import capo_pi.types.identifier_string
    import capo_pi.types.service_type
    import capo_pi.types.text_format


class GetPerformanceAnalysisReportRequest(TypedDict, closed=True):
    service_type: "capo_pi.types.service_type.ServiceType"
    """<p>The Amazon Web Services service for which Performance Insights will return metrics. Valid value is <code>RDS</code>.</p>"""
    identifier: "capo_pi.types.identifier_string.IdentifierString"
    """<p>An immutable identifier for a data source that is unique for an Amazon Web Services Region. Performance Insights gathers metrics from this data source. In the console, the identifier is shown as <i>ResourceID</i>. When you call <code>DescribeDBInstances</code>, the identifier is returned as <code>DbiResourceId</code>.</p> <p>To use a DB instance as a data source, specify its <code>DbiResourceId</code> value. For example, specify <code>db-ABCDEFGHIJKLMNOPQRSTU1VW2X</code>.</p>"""
    analysis_report_id: "capo_pi.types.analysis_report_id.AnalysisReportId"
    """<p>A unique identifier of the created analysis report. For example, <code>report-12345678901234567</code> </p>"""
    text_format: NotRequired["capo_pi.types.text_format.TextFormat"]
    """<p>Indicates the text format in the report. The options are <code>PLAIN_TEXT</code> or <code>MARKDOWN</code>. The default value is <code>plain text</code>.</p>"""
    accept_language: NotRequired["capo_pi.types.accept_language.AcceptLanguage"]
    """<p>The text language in the report. The default language is <code>EN_US</code> (English). </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetPerformanceAnalysisReportRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_aws_json_1_1(
        value["service_type"]
    )
    out["Identifier"] = value["identifier"]
    out["AnalysisReportId"] = value["analysis_report_id"]
    if "text_format" in value:
        import capo_pi.types.text_format

        out["TextFormat"] = capo_pi.types.text_format._serialize_aws_json_1_1(
            value["text_format"]
        )
    if "accept_language" in value:
        import capo_pi.types.accept_language

        out["AcceptLanguage"] = capo_pi.types.accept_language._serialize_aws_json_1_1(
            value["accept_language"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetPerformanceAnalysisReportRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_cbor(
        value["service_type"]
    )
    out["Identifier"] = value["identifier"]
    out["AnalysisReportId"] = value["analysis_report_id"]
    if "text_format" in value:
        import capo_pi.types.text_format

        out["TextFormat"] = capo_pi.types.text_format._serialize_cbor(
            value["text_format"]
        )
    if "accept_language" in value:
        import capo_pi.types.accept_language

        out["AcceptLanguage"] = capo_pi.types.accept_language._serialize_cbor(
            value["accept_language"]
        )
    return out
