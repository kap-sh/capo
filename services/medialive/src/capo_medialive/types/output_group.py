"""Generated from Smithy shape ``com.amazonaws.medialive#OutputGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_output
    import capo_medialive.types.__string_max32
    import capo_medialive.types.output_group_settings


class OutputGroup(TypedDict, closed=True):
    name: NotRequired["capo_medialive.types.__string_max32.__stringMax32"]
    """Custom output group name optionally defined by the user."""
    output_group_settings: NotRequired[
        "capo_medialive.types.output_group_settings.OutputGroupSettings"
    ]
    """Settings associated with the output group."""
    outputs: NotRequired["capo_medialive.types.__list_of_output.__listOfOutput"]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputGroup) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "output_group_settings" in value:
        import capo_medialive.types.output_group_settings

        out["outputGroupSettings"] = (
            capo_medialive.types.output_group_settings._serialize_json(
                value["output_group_settings"]
            )
        )
    if "outputs" in value:
        import capo_medialive.types.__list_of_output

        out["outputs"] = capo_medialive.types.__list_of_output._serialize_json(
            value["outputs"]
        )
    return out


def _deserialize_json(data: dict) -> OutputGroup:
    out: OutputGroup = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("outputGroupSettings") is not None:
        import capo_medialive.types.output_group_settings

        out["output_group_settings"] = (
            capo_medialive.types.output_group_settings._deserialize_json(
                data["outputGroupSettings"]
            )
        )
    if data.get("outputs") is not None:
        import capo_medialive.types.__list_of_output

        out["outputs"] = capo_medialive.types.__list_of_output._deserialize_json(
            data["outputs"]
        )
    return out
