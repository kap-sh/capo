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
def _serialize_cbor(value: ResourceActivitiesFilter) -> dict:
    out: dict = {}
    import capo_assurance.types.resource_activities_filter_name

    out["name"] = capo_assurance.types.resource_activities_filter_name._serialize_cbor(
        value["name"]
    )
    import capo_assurance.types.agent_session_id_value_list

    out["values"] = capo_assurance.types.agent_session_id_value_list._serialize_cbor(
        value["values"]
    )
    return out
