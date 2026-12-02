"""Generated from Smithy shape ``com.amazonaws.route53#ChangeHistoryFeature``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.feature_enablement
    import capo_route_53.types.time_stamp


class ChangeHistoryFeature(TypedDict, closed=True):
    status: NotRequired["capo_route_53.types.feature_enablement.FeatureEnablement"]
    """<p>Indicates whether Change History is turned on for the hosted zone. Valid values are the following:</p> <ul> <li> <p> <code>ENABLED</code>: Change History is turned on for the hosted zone.</p> </li> <li> <p> <code>DISABLED</code>: Change History is turned off for the hosted zone.</p> </li> </ul> <p>Route 53 turns Change History on or off when the hosted zone moves to or from a tier that includes it.</p>"""
    retention_starts_at: NotRequired["capo_route_53.types.time_stamp.TimeStamp"]
    """<p>The earliest date and time from which you can read the change history of the hosted zone. Route 53 returns this value only when <code>Status</code> is <code>ENABLED</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ChangeHistoryFeature, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "status" in value:
        import capo_route_53.types.feature_enablement

        capo_route_53.types.feature_enablement.serialize_xml(
            value["status"], el, "Status"
        )
    if "retention_starts_at" in value:
        import capo_route_53.types.time_stamp

        capo_route_53.types.time_stamp.serialize_xml(
            value["retention_starts_at"], el, "RetentionStartsAt"
        )


def deserialize_xml(el: Element) -> ChangeHistoryFeature:
    out: ChangeHistoryFeature = {}  # type: ignore[typeddict-item]
    child_status = el.find("Status")
    if child_status is not None:
        import capo_route_53.types.feature_enablement

        out["status"] = capo_route_53.types.feature_enablement.deserialize_xml(
            child_status
        )
    child_retention_starts_at = el.find("RetentionStartsAt")
    if child_retention_starts_at is not None:
        import capo_route_53.types.time_stamp

        out["retention_starts_at"] = capo_route_53.types.time_stamp.deserialize_xml(
            child_retention_starts_at
        )
    return out
