"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateConformancePackComplianceCount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.integer


class AggregateConformancePackComplianceCount(TypedDict, closed=True):
    compliant_conformance_pack_count: "capo_config_service.types.integer.Integer"
    """<p>Number of compliant conformance packs.</p>"""
    non_compliant_conformance_pack_count: "capo_config_service.types.integer.Integer"
    """<p>Number of noncompliant conformance packs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateConformancePackComplianceCount:
    out: AggregateConformancePackComplianceCount = {}  # type: ignore[typeddict-item]
    if data.get("CompliantConformancePackCount") is not None:
        out["compliant_conformance_pack_count"] = data["CompliantConformancePackCount"]
    else:
        out["compliant_conformance_pack_count"] = 0
    if data.get("NonCompliantConformancePackCount") is not None:
        out["non_compliant_conformance_pack_count"] = data[
            "NonCompliantConformancePackCount"
        ]
    else:
        out["non_compliant_conformance_pack_count"] = 0
    return out
