"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#AdditionalLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.limit_name
    import capo_elasticsearch_service.types.limit_value_list


class AdditionalLimit(TypedDict, closed=True):
    limit_name: NotRequired["capo_elasticsearch_service.types.limit_name.LimitName"]
    """<p> Name of Additional Limit is specific to a given InstanceType and for each of it's <code> <a>InstanceRole</a> </code> etc. <br></br> Attributes and their details: <br></br> <ul> <li>MaximumNumberOfDataNodesSupported</li> This attribute will be present in Master node only to specify how much data nodes upto which given <code> <a>ESPartitionInstanceType</a> </code> can support as master node. <li>MaximumNumberOfDataNodesWithoutMasterNode</li> This attribute will be present in Data node only to specify how much data nodes of given <code> <a>ESPartitionInstanceType</a> </code> upto which you don't need any master nodes to govern them. </ul> </p>"""
    limit_values: NotRequired[
        "capo_elasticsearch_service.types.limit_value_list.LimitValueList"
    ]
    """<p> Value for given <code> <a>AdditionalLimit$LimitName</a> </code> . </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdditionalLimit:
    out: AdditionalLimit = {}  # type: ignore[typeddict-item]
    if data.get("LimitName") is not None:
        out["limit_name"] = data["LimitName"]
    if data.get("LimitValues") is not None:
        import capo_elasticsearch_service.types.limit_value_list

        out["limit_values"] = (
            capo_elasticsearch_service.types.limit_value_list._deserialize_json(
                data["LimitValues"]
            )
        )
    return out
