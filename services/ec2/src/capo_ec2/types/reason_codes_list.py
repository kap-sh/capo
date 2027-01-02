"""Generated from Smithy shape ``com.amazonaws.ec2#ReasonCodesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.report_instance_reason_codes

ReasonCodesList: TypeAlias = list[
    "capo_ec2.types.report_instance_reason_codes.ReportInstanceReasonCodes"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReasonCodesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.report_instance_reason_codes

        capo_ec2.types.report_instance_reason_codes._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
