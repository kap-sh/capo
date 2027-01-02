"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#GeneratedReportDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.generated_report

GeneratedReportDetails: TypeAlias = list[
    "capo_arc_region_switch.types.generated_report.GeneratedReport"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> GeneratedReportDetails:
    import capo_arc_region_switch.types.generated_report

    out: GeneratedReportDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.generated_report._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GeneratedReportDetails:
    import capo_arc_region_switch.types.generated_report

    out: GeneratedReportDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.generated_report._deserialize_cbor(item)
        )
    return out
