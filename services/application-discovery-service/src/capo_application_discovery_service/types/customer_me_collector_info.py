"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#CustomerMeCollectorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.integer


class CustomerMeCollectorInfo(TypedDict, closed=True):
    active_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The number of active Migration Evaluator collectors. </p>"""
    healthy_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The number of healthy Migration Evaluator collectors. </p>"""
    deny_listed_me_collectors: (
        "capo_application_discovery_service.types.integer.Integer"
    )
    """<p> The number of deny-listed Migration Evaluator collectors. </p>"""
    shutdown_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The number of Migration Evaluator collectors with <code>SHUTDOWN</code> status. </p>"""
    unhealthy_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The number of unhealthy Migration Evaluator collectors. </p>"""
    total_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The total number of Migration Evaluator collectors. </p>"""
    unknown_me_collectors: "capo_application_discovery_service.types.integer.Integer"
    """<p> The number of unknown Migration Evaluator collectors. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomerMeCollectorInfo:
    out: CustomerMeCollectorInfo = {}  # type: ignore[typeddict-item]
    if data.get("activeMeCollectors") is not None:
        out["active_me_collectors"] = data["activeMeCollectors"]
    else:
        out["active_me_collectors"] = 0
    if data.get("healthyMeCollectors") is not None:
        out["healthy_me_collectors"] = data["healthyMeCollectors"]
    else:
        out["healthy_me_collectors"] = 0
    if data.get("denyListedMeCollectors") is not None:
        out["deny_listed_me_collectors"] = data["denyListedMeCollectors"]
    else:
        out["deny_listed_me_collectors"] = 0
    if data.get("shutdownMeCollectors") is not None:
        out["shutdown_me_collectors"] = data["shutdownMeCollectors"]
    else:
        out["shutdown_me_collectors"] = 0
    if data.get("unhealthyMeCollectors") is not None:
        out["unhealthy_me_collectors"] = data["unhealthyMeCollectors"]
    else:
        out["unhealthy_me_collectors"] = 0
    if data.get("totalMeCollectors") is not None:
        out["total_me_collectors"] = data["totalMeCollectors"]
    else:
        out["total_me_collectors"] = 0
    if data.get("unknownMeCollectors") is not None:
        out["unknown_me_collectors"] = data["unknownMeCollectors"]
    else:
        out["unknown_me_collectors"] = 0
    return out
