"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.agent_session_id_value_list
    import capo_assurance.types.resource_activities_filter_name


class ResourceActivitiesFilter(TypedDict, closed=True):
    name: "capo_assurance.types.resource_activities_filter_name.ResourceActivitiesFilterName"
    """<p>The field to filter on. The only supported value is <code>sessionId</code>.</p>"""
    values: "capo_assurance.types.agent_session_id_value_list.AgentSessionIdValueList"
    """<p>The values to match exactly. A result matches the filter if it matches any of these values.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesFilter) -> dict:
    out: dict = {}
    import capo_assurance.types.resource_activities_filter_name

    out["name"] = capo_assurance.types.resource_activities_filter_name.serialize_cbor(
        value["name"]
    )
    import capo_assurance.types.agent_session_id_value_list

    out["values"] = capo_assurance.types.agent_session_id_value_list.serialize_cbor(
        value["values"]
    )
    return out


def deserialize_cbor(data: dict) -> ResourceActivitiesFilter:
    out: ResourceActivitiesFilter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_assurance.types.resource_activities_filter_name

        out["name"] = (
            capo_assurance.types.resource_activities_filter_name.deserialize_cbor(
                data["name"]
            )
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_assurance.types.resource_activities_filter_name.ResourceActivitiesFilterName",
            "",
        )
    if data.get("values") is not None:
        import capo_assurance.types.agent_session_id_value_list

        out["values"] = (
            capo_assurance.types.agent_session_id_value_list.deserialize_cbor(
                data["values"]
            )
        )
    else:
        out["values"] = []
    return out
