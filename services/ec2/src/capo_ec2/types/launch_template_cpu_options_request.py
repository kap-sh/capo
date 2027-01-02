"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateCpuOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.amd_sev_snp_specification
    import capo_ec2.types.integer
    import capo_ec2.types.nested_virtualization_specification


class LaunchTemplateCpuOptionsRequest(TypedDict, closed=True):
    core_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of CPU cores for the instance.</p>"""
    threads_per_core: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of threads per CPU core. To disable multithreading for the instance, specify a value of <code>1</code>. Otherwise, specify the default value of <code>2</code>.</p>"""
    amd_sev_snp: NotRequired[
        "capo_ec2.types.amd_sev_snp_specification.AmdSevSnpSpecification"
    ]
    """<p>Indicates whether to enable the instance for AMD SEV-SNP. AMD SEV-SNP is supported with M6a, R6a, and C6a instance types only. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html">AMD SEV-SNP for Amazon EC2 instances</a>.</p>"""
    nested_virtualization: NotRequired[
        "capo_ec2.types.nested_virtualization_specification.NestedVirtualizationSpecification"
    ]
    """<p>Indicates whether to enable the instance for nested virtualization. Nested virtualization is supported only on 8th generation Intel-based instance types (c8i, m8i, r8i, and their flex variants). When nested virtualization is enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateCpuOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "core_count" in value:
        pairs.append((f"{key_prefix}CoreCount", str(value["core_count"])))
    if "threads_per_core" in value:
        pairs.append((f"{key_prefix}ThreadsPerCore", str(value["threads_per_core"])))
    if "amd_sev_snp" in value:
        import capo_ec2.types.amd_sev_snp_specification

        capo_ec2.types.amd_sev_snp_specification._serialize_ec2_query(
            value["amd_sev_snp"], pairs, f"{key_prefix}AmdSevSnp"
        )
    if "nested_virtualization" in value:
        import capo_ec2.types.nested_virtualization_specification

        capo_ec2.types.nested_virtualization_specification._serialize_ec2_query(
            value["nested_virtualization"], pairs, f"{key_prefix}NestedVirtualization"
        )
