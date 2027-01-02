"""Generated from Smithy shape ``com.amazonaws.greengrass#CoreDefinitionVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_core


class CoreDefinitionVersion(TypedDict, closed=True):
    cores: NotRequired["capo_greengrass.types.__list_of_core.__listOfCore"]
    """A list of cores in the core definition version."""


# --- restJson1 ser/de ---
def _serialize_json(value: CoreDefinitionVersion) -> dict:
    out: dict = {}
    if "cores" in value:
        import capo_greengrass.types.__list_of_core

        out["Cores"] = capo_greengrass.types.__list_of_core._serialize_json(
            value["cores"]
        )
    return out


def _deserialize_json(data: dict) -> CoreDefinitionVersion:
    out: CoreDefinitionVersion = {}  # type: ignore[typeddict-item]
    if data.get("Cores") is not None:
        import capo_greengrass.types.__list_of_core

        out["cores"] = capo_greengrass.types.__list_of_core._deserialize_json(
            data["Cores"]
        )
    return out
