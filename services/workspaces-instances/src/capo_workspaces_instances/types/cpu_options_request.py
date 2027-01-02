"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CpuOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.amd_sev_snp_enum
    import capo_workspaces_instances.types.nested_virtualization_enum
    import capo_workspaces_instances.types.non_negative_integer


class CpuOptionsRequest(TypedDict, closed=True):
    amd_sev_snp: NotRequired[
        "capo_workspaces_instances.types.amd_sev_snp_enum.AmdSevSnpEnum"
    ]
    """<p>AMD Secure Encrypted Virtualization configuration.</p>"""
    core_count: NotRequired[
        "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
    ]
    """<p>Number of CPU cores to allocate.</p>"""
    threads_per_core: NotRequired[
        "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
    ]
    """<p>Number of threads per CPU core.</p>"""
    nested_virtualization: NotRequired[
        "capo_workspaces_instances.types.nested_virtualization_enum.NestedVirtualizationEnum"
    ]
    """<p>Specifies whether to enable or disable nested virtualization.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CpuOptionsRequest) -> dict:
    out: dict = {}
    if "amd_sev_snp" in value:
        import capo_workspaces_instances.types.amd_sev_snp_enum

        out["AmdSevSnp"] = (
            capo_workspaces_instances.types.amd_sev_snp_enum._serialize_aws_json_1_0(
                value["amd_sev_snp"]
            )
        )
    if "core_count" in value:
        out["CoreCount"] = value["core_count"]
    if "threads_per_core" in value:
        out["ThreadsPerCore"] = value["threads_per_core"]
    if "nested_virtualization" in value:
        import capo_workspaces_instances.types.nested_virtualization_enum

        out["NestedVirtualization"] = (
            capo_workspaces_instances.types.nested_virtualization_enum._serialize_aws_json_1_0(
                value["nested_virtualization"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CpuOptionsRequest) -> dict:
    out: dict = {}
    if "amd_sev_snp" in value:
        import capo_workspaces_instances.types.amd_sev_snp_enum

        out["AmdSevSnp"] = (
            capo_workspaces_instances.types.amd_sev_snp_enum._serialize_cbor(
                value["amd_sev_snp"]
            )
        )
    if "core_count" in value:
        out["CoreCount"] = value["core_count"]
    if "threads_per_core" in value:
        out["ThreadsPerCore"] = value["threads_per_core"]
    if "nested_virtualization" in value:
        import capo_workspaces_instances.types.nested_virtualization_enum

        out["NestedVirtualization"] = (
            capo_workspaces_instances.types.nested_virtualization_enum._serialize_cbor(
                value["nested_virtualization"]
            )
        )
    return out
