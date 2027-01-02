"""Generated from Smithy shape ``com.amazonaws.continuum#PackageIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.ecosystem
    import capo_continuum.types.package_name
    import capo_continuum.types.package_version
    import capo_continuum.types.package_version_range


class PackageIdentity(TypedDict, closed=True):
    ecosystem: "capo_continuum.types.ecosystem.Ecosystem"
    """<p>The package ecosystem, such as <code>npm</code> or <code>pypi</code>.</p>"""
    name: "capo_continuum.types.package_name.PackageName"
    """<p>The package name, as used in its ecosystem.</p>"""
    version: NotRequired["capo_continuum.types.package_version.PackageVersion"]
    """<p>Exact version. Mutually exclusive with versionRange, validated server-side.</p>"""
    version_range: NotRequired[
        "capo_continuum.types.package_version_range.PackageVersionRange"
    ]
    """<p>A version range as one or more comparisons separated by commas, such as <code>&gt;=1.0, &lt;2.0</code>. Each comparison is <code>=</code>, <code>&gt;</code>, <code>&gt;=</code>, <code>&lt;</code>, or <code>&lt;=</code> followed by a version in the ecosystem's own format. Ecosystem shorthands such as <code>^1.0</code> or <code>~=1.2</code> aren't accepted. Mutually exclusive with version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageIdentity) -> dict:
    out: dict = {}
    out["ecosystem"] = value["ecosystem"]
    out["name"] = value["name"]
    if "version" in value:
        out["version"] = value["version"]
    if "version_range" in value:
        out["versionRange"] = value["version_range"]
    return out


def _deserialize_json(data: dict) -> PackageIdentity:
    out: PackageIdentity = {}  # type: ignore[typeddict-item]
    if data.get("ecosystem") is not None:
        out["ecosystem"] = data["ecosystem"]
    else:
        out["ecosystem"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("versionRange") is not None:
        out["version_range"] = data["versionRange"]
    return out
