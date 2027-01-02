"""Generated from Smithy shape ``com.amazonaws.ec2#ProvisionedBandwidth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.string


class ProvisionedBandwidth(TypedDict, closed=True):
    provision_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>Reserved.</p>"""
    provisioned: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""
    request_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>Reserved.</p>"""
    requested: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""
    status: NotRequired["capo_ec2.types.string.String"]
    """<p>Reserved.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ProvisionedBandwidth:
    out: ProvisionedBandwidth = {}  # type: ignore[typeddict-item]
    child_provision_time = el.find("provisionTime")
    if child_provision_time is not None:
        import capo_ec2.types.date_time

        out["provision_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_provision_time
        )
    child_provisioned = el.find("provisioned")
    if child_provisioned is not None:
        out["provisioned"] = str(child_provisioned.text or "")
    child_request_time = el.find("requestTime")
    if child_request_time is not None:
        import capo_ec2.types.date_time

        out["request_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_request_time
        )
    child_requested = el.find("requested")
    if child_requested is not None:
        out["requested"] = str(child_requested.text or "")
    child_status = el.find("status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    return out
