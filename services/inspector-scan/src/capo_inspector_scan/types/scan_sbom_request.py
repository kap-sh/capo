"""Generated from Smithy shape ``com.amazonaws.inspectorscan#ScanSbomRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector_scan.types.output_format
    import capo_inspector_scan.types.sbom
    import capo_inspector_scan.types.scan_duplicates
    import capo_inspector_scan.types.truncated
    import capo_inspector_scan.types.use_vendor_advisories


class ScanSbomRequest(TypedDict, closed=True):
    sbom: "capo_inspector_scan.types.sbom.Sbom"
    """<p>The JSON file for the SBOM you want to scan. The SBOM must be in CycloneDX 1.5 format. This format limits you to passing 5000 components before throwing a <code>ValidException</code> error.</p>"""
    output_format: NotRequired["capo_inspector_scan.types.output_format.OutputFormat"]
    """<p>The output format for the vulnerability report.</p>"""
    truncated: NotRequired["capo_inspector_scan.types.truncated.Truncated"]
    """<p>Specifies whether to return only the ID and affected components for each vulnerability. The default is <code>false</code>.</p>"""
    scan_duplicates: NotRequired[
        "capo_inspector_scan.types.scan_duplicates.ScanDuplicates"
    ]
    """<p>Specifies whether to scan components that the SBOM identifies as duplicates. If <code>true</code>, the scan includes them. If <code>false</code> or not set, the scan skips them.</p>"""
    use_vendor_advisories: NotRequired[
        "capo_inspector_scan.types.use_vendor_advisories.UseVendorAdvisories"
    ]
    """<p>Specifies whether to return vendor advisory IDs as vulnerabilities when available. Currently supported for Amazon Linux 2023 only. The default is <code>false</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScanSbomRequest) -> dict:
    out: dict = {}
    out["sbom"] = value["sbom"]
    if "output_format" in value:
        import capo_inspector_scan.types.output_format

        out["outputFormat"] = capo_inspector_scan.types.output_format._serialize_json(
            value["output_format"]
        )
    if "truncated" in value:
        out["truncated"] = value["truncated"]
    if "scan_duplicates" in value:
        out["scanDuplicates"] = value["scan_duplicates"]
    if "use_vendor_advisories" in value:
        out["useVendorAdvisories"] = value["use_vendor_advisories"]
    return out
