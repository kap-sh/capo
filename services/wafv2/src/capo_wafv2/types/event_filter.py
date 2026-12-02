"""Generated from Smithy shape ``com.amazonaws.wafv2#EventFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.event_filter_key
    import capo_wafv2.types.filter_value_list


class EventFilter(TypedDict, closed=True):
    name: "capo_wafv2.types.event_filter_key.EventFilterKey"
    """<p>The name of the field to filter on. Valid values:</p> <ul> <li> <p> <code>EVENT_CATEGORY</code> - Filter by event category. The only supported filter value is <code>API_SECURITY</code>.</p> </li> <li> <p> <code>RESOURCE_ARN</code> - Filter by protected resource. The filter values are the Amazon Resource Name (ARN)s of the protected resources.</p> </li> </ul>"""
    values: "capo_wafv2.types.filter_value_list.FilterValueList"
    """<p>The values to filter on. You can specify up to 10 values.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EventFilter) -> dict:
    out: dict = {}
    import capo_wafv2.types.event_filter_key

    out["Name"] = capo_wafv2.types.event_filter_key.serialize_aws_json_1_1(
        value["name"]
    )
    import capo_wafv2.types.filter_value_list

    out["Values"] = capo_wafv2.types.filter_value_list.serialize_aws_json_1_1(
        value["values"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> EventFilter:
    out: EventFilter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_wafv2.types.event_filter_key

        out["name"] = capo_wafv2.types.event_filter_key.deserialize_aws_json_1_1(
            data["Name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_wafv2.types.event_filter_key.EventFilterKey", ""
        )
    if data.get("Values") is not None:
        import capo_wafv2.types.filter_value_list

        out["values"] = capo_wafv2.types.filter_value_list.deserialize_aws_json_1_1(
            data["Values"]
        )
    else:
        out["values"] = []
    return out
