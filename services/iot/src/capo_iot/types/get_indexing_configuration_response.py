"""Generated from Smithy shape ``com.amazonaws.iot#GetIndexingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.thing_group_indexing_configuration
    import capo_iot.types.thing_indexing_configuration


class GetIndexingConfigurationResponse(TypedDict, closed=True):
    thing_indexing_configuration: NotRequired[
        "capo_iot.types.thing_indexing_configuration.ThingIndexingConfiguration"
    ]
    """<p>Thing indexing configuration.</p>"""
    thing_group_indexing_configuration: NotRequired[
        "capo_iot.types.thing_group_indexing_configuration.ThingGroupIndexingConfiguration"
    ]
    """<p>The index configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIndexingConfigurationResponse:
    out: GetIndexingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("thingIndexingConfiguration") is not None:
        import capo_iot.types.thing_indexing_configuration

        out["thing_indexing_configuration"] = (
            capo_iot.types.thing_indexing_configuration._deserialize_json(
                data["thingIndexingConfiguration"]
            )
        )
    if data.get("thingGroupIndexingConfiguration") is not None:
        import capo_iot.types.thing_group_indexing_configuration

        out["thing_group_indexing_configuration"] = (
            capo_iot.types.thing_group_indexing_configuration._deserialize_json(
                data["thingGroupIndexingConfiguration"]
            )
        )
    return out
