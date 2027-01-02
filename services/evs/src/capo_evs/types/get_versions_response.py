"""Generated from Smithy shape ``com.amazonaws.evs#GetVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_evs.types.instance_type_esx_versions_list
    import capo_evs.types.vcf_version_list


class GetVersionsResponse(TypedDict, closed=True):
    vcf_versions: "capo_evs.types.vcf_version_list.VcfVersionList"
    """<p>A list of VCF versions with their availability status, default ESX version, and instance types.</p>"""
    instance_type_esx_versions: (
        "capo_evs.types.instance_type_esx_versions_list.InstanceTypeEsxVersionsList"
    )
    """<p>A list of EC2 instance types and their available ESX versions.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetVersionsResponse:
    out: GetVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("vcfVersions") is not None:
        import capo_evs.types.vcf_version_list

        out["vcf_versions"] = capo_evs.types.vcf_version_list._deserialize_aws_json_1_0(
            data["vcfVersions"]
        )
    else:
        out["vcf_versions"] = []
    if data.get("instanceTypeEsxVersions") is not None:
        import capo_evs.types.instance_type_esx_versions_list

        out["instance_type_esx_versions"] = (
            capo_evs.types.instance_type_esx_versions_list._deserialize_aws_json_1_0(
                data["instanceTypeEsxVersions"]
            )
        )
    else:
        out["instance_type_esx_versions"] = []
    return out
