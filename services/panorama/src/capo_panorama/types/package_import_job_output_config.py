"""Generated from Smithy shape ``com.amazonaws.panorama#PackageImportJobOutputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.package_version_output_config


class PackageImportJobOutputConfig(TypedDict, closed=True):
    package_version_output_config: NotRequired[
        "capo_panorama.types.package_version_output_config.PackageVersionOutputConfig"
    ]
    """<p>The package version's output configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageImportJobOutputConfig) -> dict:
    out: dict = {}
    if "package_version_output_config" in value:
        import capo_panorama.types.package_version_output_config

        out["PackageVersionOutputConfig"] = (
            capo_panorama.types.package_version_output_config._serialize_json(
                value["package_version_output_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PackageImportJobOutputConfig:
    out: PackageImportJobOutputConfig = {}  # type: ignore[typeddict-item]
    if data.get("PackageVersionOutputConfig") is not None:
        import capo_panorama.types.package_version_output_config

        out["package_version_output_config"] = (
            capo_panorama.types.package_version_output_config._deserialize_json(
                data["PackageVersionOutputConfig"]
            )
        )
    return out
