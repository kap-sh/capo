"""Generated from Smithy shape ``com.amazonaws.panorama#PackageImportJobInputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.package_version_input_config


class PackageImportJobInputConfig(TypedDict, closed=True):
    package_version_input_config: NotRequired[
        "capo_panorama.types.package_version_input_config.PackageVersionInputConfig"
    ]
    """<p>The package version's input configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PackageImportJobInputConfig) -> dict:
    out: dict = {}
    if "package_version_input_config" in value:
        import capo_panorama.types.package_version_input_config

        out["PackageVersionInputConfig"] = (
            capo_panorama.types.package_version_input_config._serialize_json(
                value["package_version_input_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PackageImportJobInputConfig:
    out: PackageImportJobInputConfig = {}  # type: ignore[typeddict-item]
    if data.get("PackageVersionInputConfig") is not None:
        import capo_panorama.types.package_version_input_config

        out["package_version_input_config"] = (
            capo_panorama.types.package_version_input_config._deserialize_json(
                data["PackageVersionInputConfig"]
            )
        )
    return out
