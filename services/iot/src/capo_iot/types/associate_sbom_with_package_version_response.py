"""Generated from Smithy shape ``com.amazonaws.iot#AssociateSbomWithPackageVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.package_name
    import capo_iot.types.sbom
    import capo_iot.types.sbom_validation_status
    import capo_iot.types.version_name


class AssociateSbomWithPackageVersionResponse(TypedDict, closed=True):
    package_name: NotRequired["capo_iot.types.package_name.PackageName"]
    """<p>The name of the new software package.</p>"""
    version_name: NotRequired["capo_iot.types.version_name.VersionName"]
    """<p>The name of the new package version.</p>"""
    sbom: NotRequired["capo_iot.types.sbom.Sbom"]
    sbom_validation_status: NotRequired[
        "capo_iot.types.sbom_validation_status.SbomValidationStatus"
    ]
    """<p>The status of the initial validation for the software bill of materials against the Software Package Data Exchange (SPDX) and CycloneDX industry standard formats.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateSbomWithPackageVersionResponse:
    out: AssociateSbomWithPackageVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("packageName") is not None:
        out["package_name"] = data["packageName"]
    if data.get("versionName") is not None:
        out["version_name"] = data["versionName"]
    if data.get("sbom") is not None:
        import capo_iot.types.sbom

        out["sbom"] = capo_iot.types.sbom._deserialize_json(data["sbom"])
    if data.get("sbomValidationStatus") is not None:
        import capo_iot.types.sbom_validation_status

        out["sbom_validation_status"] = (
            capo_iot.types.sbom_validation_status._deserialize_json(
                data["sbomValidationStatus"]
            )
        )
    return out
