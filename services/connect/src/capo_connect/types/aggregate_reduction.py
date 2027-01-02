"""Generated from Smithy shape ``com.amazonaws.connect#AggregateReduction``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.event_aggregate_list


class AggregateReduction(TypedDict, closed=True):
    aggregates: "capo_connect.types.event_aggregate_list.EventAggregateList"
    """<p>The aggregates computed over the related rows. Beyond <code>$EXISTS</code>, the metric can read only the aliases defined here from the related event source. Each <code>Alias</code> must be unique within the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AggregateReduction) -> dict:
    out: dict = {}
    import capo_connect.types.event_aggregate_list

    out["Aggregates"] = capo_connect.types.event_aggregate_list._serialize_json(
        value["aggregates"]
    )
    return out


def _deserialize_json(data: dict) -> AggregateReduction:
    out: AggregateReduction = {}  # type: ignore[typeddict-item]
    if data.get("Aggregates") is not None:
        import capo_connect.types.event_aggregate_list

        out["aggregates"] = capo_connect.types.event_aggregate_list._deserialize_json(
            data["Aggregates"]
        )
    else:
        out["aggregates"] = []
    return out
