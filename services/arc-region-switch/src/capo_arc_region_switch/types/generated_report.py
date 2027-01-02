"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#GeneratedReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_arc_region_switch.types.report_output


class GeneratedReport(TypedDict, closed=True):
    report_generation_time: NotRequired["datetime.datetime"]
    """<p>The timestamp when the report was generated.</p>"""
    report_output: NotRequired[
        "capo_arc_region_switch.types.report_output.ReportOutput"
    ]
    """<p>The output location or cause of a failure in report generation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GeneratedReport:
    out: GeneratedReport = {}  # type: ignore[typeddict-item]
    if data.get("reportGenerationTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["report_generation_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["reportGenerationTime"]
            )
        )
    if data.get("reportOutput") is not None:
        import capo_arc_region_switch.types.report_output

        out["report_output"] = (
            capo_arc_region_switch.types.report_output._deserialize_aws_json_1_0(
                data["reportOutput"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GeneratedReport:
    out: GeneratedReport = {}  # type: ignore[typeddict-item]
    if data.get("reportGenerationTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["report_generation_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_cbor(
                data["reportGenerationTime"]
            )
        )
    if data.get("reportOutput") is not None:
        import capo_arc_region_switch.types.report_output

        out["report_output"] = (
            capo_arc_region_switch.types.report_output._deserialize_cbor(
                data["reportOutput"]
            )
        )
    return out
