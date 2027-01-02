"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpdateCloneRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.cutover_request_options
    import capo_elasticsearch_service.types.domain_name
    import capo_elasticsearch_service.types.retention_options
    import capo_elasticsearch_service.types.traffic_split_request_options


class UpdateCloneRequest(TypedDict, closed=True):
    domain_name: "capo_elasticsearch_service.types.domain_name.DomainName"
    """<p>The name of the domain that has a cloned blue/green upgrade in progress.</p>"""
    traffic_split_options: NotRequired[
        "capo_elasticsearch_service.types.traffic_split_request_options.TrafficSplitRequestOptions"
    ]
    """<p>Shifts a percentage of search traffic from the primary cluster to the cloned cluster.</p>"""
    cutover_options: NotRequired[
        "capo_elasticsearch_service.types.cutover_request_options.CutoverRequestOptions"
    ]
    """<p>Cuts the domain over to the cloned cluster or back to the primary cluster.</p>"""
    retention_options: NotRequired[
        "capo_elasticsearch_service.types.retention_options.RetentionOptions"
    ]
    """<p>Changes the retention period, or ends it after cutover completes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCloneRequest) -> dict:
    out: dict = {}
    if "traffic_split_options" in value:
        import capo_elasticsearch_service.types.traffic_split_request_options

        out["TrafficSplitOptions"] = (
            capo_elasticsearch_service.types.traffic_split_request_options._serialize_json(
                value["traffic_split_options"]
            )
        )
    if "cutover_options" in value:
        import capo_elasticsearch_service.types.cutover_request_options

        out["CutoverOptions"] = (
            capo_elasticsearch_service.types.cutover_request_options._serialize_json(
                value["cutover_options"]
            )
        )
    if "retention_options" in value:
        import capo_elasticsearch_service.types.retention_options

        out["RetentionOptions"] = (
            capo_elasticsearch_service.types.retention_options._serialize_json(
                value["retention_options"]
            )
        )
    return out
