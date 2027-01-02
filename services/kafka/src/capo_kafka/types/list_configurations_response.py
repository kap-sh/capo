"""Generated from Smithy shape ``com.amazonaws.kafka#ListConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_configuration
    import capo_kafka.types.__string


class ListConfigurationsResponse(TypedDict, closed=True):
    configurations: NotRequired[
        "capo_kafka.types.__list_of_configuration.__listOfConfiguration"
    ]
    """<p>An array of MSK configurations.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a ListConfigurations operation is truncated, the call returns NextToken in the response. To get another batch of configurations, provide this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationsResponse:
    out: ListConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurations") is not None:
        import capo_kafka.types.__list_of_configuration

        out["configurations"] = (
            capo_kafka.types.__list_of_configuration._deserialize_json(
                data["configurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
