"""Generated from Smithy shape ``com.amazonaws.devopsguru#DescribeEventSourcesConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.event_sources_config


class DescribeEventSourcesConfigResponse(TypedDict, closed=True):
    event_sources: NotRequired[
        "capo_devops_guru.types.event_sources_config.EventSourcesConfig"
    ]
    """<p>Lists the event sources in the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeEventSourcesConfigResponse:
    out: DescribeEventSourcesConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventSources") is not None:
        import capo_devops_guru.types.event_sources_config

        out["event_sources"] = (
            capo_devops_guru.types.event_sources_config._deserialize_json(
                data["EventSources"]
            )
        )
    return out
