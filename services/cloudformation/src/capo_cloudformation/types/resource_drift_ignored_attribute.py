"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceDriftIgnoredAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.drift_ignored_reason
    import capo_cloudformation.types.resource_property_path


class ResourceDriftIgnoredAttribute(TypedDict, closed=True):
    path: NotRequired[
        "capo_cloudformation.types.resource_property_path.ResourcePropertyPath"
    ]
    """<p>Path of the resource attribute for which drift was ignored.</p>"""
    reason: NotRequired[
        "capo_cloudformation.types.drift_ignored_reason.DriftIgnoredReason"
    ]
    """<p>Reason why drift was ignored for the attribute, can have 3 possible values:</p> <ul> <li> <p> <code>WRITE_ONLY_PROPERTY</code> – Property is not included in read response for the resource’s live state.</p> </li> <li> <p> <code>MANAGED_BY_AWS</code> – Property is managed by an Amazon Web Services service and is expected to be dynamically modified.</p> </li> <li> <p> <code>SENSITIVE_PROPERTY</code> – Property has a sensitive value, such as an Amazon Web Services Secrets Manager value.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResourceDriftIgnoredAttribute:
    out: ResourceDriftIgnoredAttribute = {}  # type: ignore[typeddict-item]
    child_path = el.find("Path")
    if child_path is not None:
        out["path"] = str(child_path.text or "")
    child_reason = el.find("Reason")
    if child_reason is not None:
        import capo_cloudformation.types.drift_ignored_reason

        out["reason"] = (
            capo_cloudformation.types.drift_ignored_reason._deserialize_query(
                child_reason
            )
        )
    return out
