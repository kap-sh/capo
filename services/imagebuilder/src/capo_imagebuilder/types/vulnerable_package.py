"""Generated from Smithy shape ``com.amazonaws.imagebuilder#VulnerablePackage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.package_architecture
    import capo_imagebuilder.types.package_epoch
    import capo_imagebuilder.types.source_layer_hash


class VulnerablePackage(TypedDict, closed=True):
    name: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The name of the vulnerable package.</p>"""
    version: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The version of the vulnerable package.</p>"""
    source_layer_hash: NotRequired[
        "capo_imagebuilder.types.source_layer_hash.SourceLayerHash"
    ]
    """<p>The source layer hash of the vulnerable package.</p>"""
    epoch: NotRequired["capo_imagebuilder.types.package_epoch.PackageEpoch"]
    """<p>The epoch of the vulnerable package.</p>"""
    release: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The release of the vulnerable package.</p>"""
    arch: NotRequired[
        "capo_imagebuilder.types.package_architecture.PackageArchitecture"
    ]
    """<p>The architecture of the vulnerable package.</p>"""
    package_manager: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>The package manager of the vulnerable package.</p>"""
    file_path: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The file path of the vulnerable package.</p>"""
    fixed_in_version: NotRequired[
        "capo_imagebuilder.types.non_empty_string.NonEmptyString"
    ]
    """<p>The version of the package that contains the vulnerability fix.</p>"""
    remediation: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The code to run in your environment to update packages with a fix available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VulnerablePackage:
    out: VulnerablePackage = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("sourceLayerHash") is not None:
        out["source_layer_hash"] = data["sourceLayerHash"]
    if data.get("epoch") is not None:
        out["epoch"] = data["epoch"]
    if data.get("release") is not None:
        out["release"] = data["release"]
    if data.get("arch") is not None:
        out["arch"] = data["arch"]
    if data.get("packageManager") is not None:
        out["package_manager"] = data["packageManager"]
    if data.get("filePath") is not None:
        out["file_path"] = data["filePath"]
    if data.get("fixedInVersion") is not None:
        out["fixed_in_version"] = data["fixedInVersion"]
    if data.get("remediation") is not None:
        out["remediation"] = data["remediation"]
    return out
