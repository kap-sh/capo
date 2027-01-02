"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#SubjectNameFlagsV3``."""

from typing_extensions import NotRequired, TypedDict


class SubjectNameFlagsV3(TypedDict, closed=True):
    san_require_domain_dns: NotRequired["bool"]
    """<p>Include the domain DNS in the subject alternate name.</p>"""
    san_require_spn: NotRequired["bool"]
    """<p>Include the service principal name (SPN) in the subject alternate name.</p>"""
    san_require_directory_guid: NotRequired["bool"]
    """<p>Include the globally unique identifier (GUID) in the subject alternate name.</p>"""
    san_require_upn: NotRequired["bool"]
    """<p>Include the user principal name (UPN) in the subject alternate name.</p>"""
    san_require_email: NotRequired["bool"]
    """<p>Include the subject's email in the subject alternate name.</p>"""
    san_require_dns: NotRequired["bool"]
    """<p>Include the DNS in the subject alternate name.</p>"""
    require_dns_as_cn: NotRequired["bool"]
    """<p>Include the DNS as common name in the subject name.</p>"""
    require_email: NotRequired["bool"]
    """<p>Include the subject's email in the subject name.</p>"""
    require_common_name: NotRequired["bool"]
    """<p>Include the common name in the subject name. </p>"""
    require_directory_path: NotRequired["bool"]
    """<p>Include the directory path in the subject name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubjectNameFlagsV3) -> dict:
    out: dict = {}
    if "san_require_domain_dns" in value:
        out["SanRequireDomainDns"] = value["san_require_domain_dns"]
    if "san_require_spn" in value:
        out["SanRequireSpn"] = value["san_require_spn"]
    if "san_require_directory_guid" in value:
        out["SanRequireDirectoryGuid"] = value["san_require_directory_guid"]
    if "san_require_upn" in value:
        out["SanRequireUpn"] = value["san_require_upn"]
    if "san_require_email" in value:
        out["SanRequireEmail"] = value["san_require_email"]
    if "san_require_dns" in value:
        out["SanRequireDns"] = value["san_require_dns"]
    if "require_dns_as_cn" in value:
        out["RequireDnsAsCn"] = value["require_dns_as_cn"]
    if "require_email" in value:
        out["RequireEmail"] = value["require_email"]
    if "require_common_name" in value:
        out["RequireCommonName"] = value["require_common_name"]
    if "require_directory_path" in value:
        out["RequireDirectoryPath"] = value["require_directory_path"]
    return out


def _deserialize_json(data: dict) -> SubjectNameFlagsV3:
    out: SubjectNameFlagsV3 = {}  # type: ignore[typeddict-item]
    if data.get("SanRequireDomainDns") is not None:
        out["san_require_domain_dns"] = data["SanRequireDomainDns"]
    if data.get("SanRequireSpn") is not None:
        out["san_require_spn"] = data["SanRequireSpn"]
    if data.get("SanRequireDirectoryGuid") is not None:
        out["san_require_directory_guid"] = data["SanRequireDirectoryGuid"]
    if data.get("SanRequireUpn") is not None:
        out["san_require_upn"] = data["SanRequireUpn"]
    if data.get("SanRequireEmail") is not None:
        out["san_require_email"] = data["SanRequireEmail"]
    if data.get("SanRequireDns") is not None:
        out["san_require_dns"] = data["SanRequireDns"]
    if data.get("RequireDnsAsCn") is not None:
        out["require_dns_as_cn"] = data["RequireDnsAsCn"]
    if data.get("RequireEmail") is not None:
        out["require_email"] = data["RequireEmail"]
    if data.get("RequireCommonName") is not None:
        out["require_common_name"] = data["RequireCommonName"]
    if data.get("RequireDirectoryPath") is not None:
        out["require_directory_path"] = data["RequireDirectoryPath"]
    return out
