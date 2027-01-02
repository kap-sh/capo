"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeMultiplexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer
    import capo_medialive.types.__list_of__string
    import capo_medialive.types.__list_of_multiplex_output_destination
    import capo_medialive.types.__string
    import capo_medialive.types.multiplex_settings
    import capo_medialive.types.multiplex_state
    import capo_medialive.types.tags


class DescribeMultiplexResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """The unique arn of the multiplex."""
    availability_zones: NotRequired[
        "capo_medialive.types.__list_of__string.__listOf__string"
    ]
    """A list of availability zones for the multiplex."""
    destinations: NotRequired[
        "capo_medialive.types.__list_of_multiplex_output_destination.__listOfMultiplexOutputDestination"
    ]
    """A list of the multiplex output destinations."""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique id of the multiplex."""
    multiplex_settings: NotRequired[
        "capo_medialive.types.multiplex_settings.MultiplexSettings"
    ]
    """Configuration for a multiplex event."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the multiplex."""
    pipelines_running_count: NotRequired["capo_medialive.types.__integer.__integer"]
    """The number of currently healthy pipelines."""
    program_count: NotRequired["capo_medialive.types.__integer.__integer"]
    """The number of programs in the multiplex."""
    state: NotRequired["capo_medialive.types.multiplex_state.MultiplexState"]
    """The current state of the multiplex."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMultiplexResponse:
    out: DescribeMultiplexResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("availabilityZones") is not None:
        import capo_medialive.types.__list_of__string

        out["availability_zones"] = (
            capo_medialive.types.__list_of__string._deserialize_json(
                data["availabilityZones"]
            )
        )
    if data.get("destinations") is not None:
        import capo_medialive.types.__list_of_multiplex_output_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_multiplex_output_destination._deserialize_json(
                data["destinations"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("multiplexSettings") is not None:
        import capo_medialive.types.multiplex_settings

        out["multiplex_settings"] = (
            capo_medialive.types.multiplex_settings._deserialize_json(
                data["multiplexSettings"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("pipelinesRunningCount") is not None:
        out["pipelines_running_count"] = data["pipelinesRunningCount"]
    if data.get("programCount") is not None:
        out["program_count"] = data["programCount"]
    if data.get("state") is not None:
        import capo_medialive.types.multiplex_state

        out["state"] = capo_medialive.types.multiplex_state._deserialize_json(
            data["state"]
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._deserialize_json(data["tags"])
    return out
