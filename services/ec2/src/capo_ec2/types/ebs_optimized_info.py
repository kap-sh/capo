"""Generated from Smithy shape ``com.amazonaws.ec2#EbsOptimizedInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.baseline_bandwidth_in_mbps
    import capo_ec2.types.baseline_iops
    import capo_ec2.types.baseline_throughput_in_m_bps
    import capo_ec2.types.maximum_bandwidth_in_mbps
    import capo_ec2.types.maximum_iops
    import capo_ec2.types.maximum_throughput_in_m_bps


class EbsOptimizedInfo(TypedDict, closed=True):
    baseline_bandwidth_in_mbps: NotRequired[
        "capo_ec2.types.baseline_bandwidth_in_mbps.BaselineBandwidthInMbps"
    ]
    """<p>The baseline bandwidth performance for an EBS-optimized instance type, in Mbps.</p>"""
    baseline_throughput_in_m_bps: NotRequired[
        "capo_ec2.types.baseline_throughput_in_m_bps.BaselineThroughputInMBps"
    ]
    """<p>The baseline throughput performance for an EBS-optimized instance type, in MB/s.</p>"""
    baseline_iops: NotRequired["capo_ec2.types.baseline_iops.BaselineIops"]
    """<p>The baseline input/output storage operations per seconds for an EBS-optimized instance type.</p>"""
    maximum_bandwidth_in_mbps: NotRequired[
        "capo_ec2.types.maximum_bandwidth_in_mbps.MaximumBandwidthInMbps"
    ]
    """<p>The maximum bandwidth performance for an EBS-optimized instance type, in Mbps.</p>"""
    maximum_throughput_in_m_bps: NotRequired[
        "capo_ec2.types.maximum_throughput_in_m_bps.MaximumThroughputInMBps"
    ]
    """<p>The maximum throughput performance for an EBS-optimized instance type, in MB/s.</p>"""
    maximum_iops: NotRequired["capo_ec2.types.maximum_iops.MaximumIops"]
    """<p>The maximum input/output storage operations per second for an EBS-optimized instance type.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EbsOptimizedInfo:
    out: EbsOptimizedInfo = {}  # type: ignore[typeddict-item]
    child_baseline_bandwidth_in_mbps = el.find("baselineBandwidthInMbps")
    if child_baseline_bandwidth_in_mbps is not None:
        out["baseline_bandwidth_in_mbps"] = int(
            child_baseline_bandwidth_in_mbps.text or ""
        )
    child_baseline_throughput_in_m_bps = el.find("baselineThroughputInMBps")
    if child_baseline_throughput_in_m_bps is not None:
        out["baseline_throughput_in_m_bps"] = float(
            child_baseline_throughput_in_m_bps.text or ""
        )
    child_baseline_iops = el.find("baselineIops")
    if child_baseline_iops is not None:
        out["baseline_iops"] = int(child_baseline_iops.text or "")
    child_maximum_bandwidth_in_mbps = el.find("maximumBandwidthInMbps")
    if child_maximum_bandwidth_in_mbps is not None:
        out["maximum_bandwidth_in_mbps"] = int(
            child_maximum_bandwidth_in_mbps.text or ""
        )
    child_maximum_throughput_in_m_bps = el.find("maximumThroughputInMBps")
    if child_maximum_throughput_in_m_bps is not None:
        out["maximum_throughput_in_m_bps"] = float(
            child_maximum_throughput_in_m_bps.text or ""
        )
    child_maximum_iops = el.find("maximumIops")
    if child_maximum_iops is not None:
        out["maximum_iops"] = int(child_maximum_iops.text or "")
    return out
