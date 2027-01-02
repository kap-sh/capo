"""Generated from Smithy shape ``com.amazonaws.mediatailor#HttpPackageConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.http_package_configuration

HttpPackageConfigurations: TypeAlias = list[
    "capo_mediatailor.types.http_package_configuration.HttpPackageConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpPackageConfigurations) -> list:
    import capo_mediatailor.types.http_package_configuration

    out: list = []
    for item in value:
        out.append(
            capo_mediatailor.types.http_package_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> HttpPackageConfigurations:
    import capo_mediatailor.types.http_package_configuration

    out: HttpPackageConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediatailor.types.http_package_configuration._deserialize_json(item)
        )
    return out
