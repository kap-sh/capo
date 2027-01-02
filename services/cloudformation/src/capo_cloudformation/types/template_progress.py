"""Generated from Smithy shape ``com.amazonaws.cloudformation#TemplateProgress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resources_failed
    import capo_cloudformation.types.resources_pending
    import capo_cloudformation.types.resources_processing
    import capo_cloudformation.types.resources_succeeded


class TemplateProgress(TypedDict, closed=True):
    resources_succeeded: NotRequired[
        "capo_cloudformation.types.resources_succeeded.ResourcesSucceeded"
    ]
    """<p>The number of resources that succeeded the template generation.</p>"""
    resources_failed: NotRequired[
        "capo_cloudformation.types.resources_failed.ResourcesFailed"
    ]
    """<p>The number of resources that failed the template generation.</p>"""
    resources_processing: NotRequired[
        "capo_cloudformation.types.resources_processing.ResourcesProcessing"
    ]
    """<p>The number of resources that are in-process for the template generation.</p>"""
    resources_pending: NotRequired[
        "capo_cloudformation.types.resources_pending.ResourcesPending"
    ]
    """<p>The number of resources that are still pending the template generation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TemplateProgress:
    out: TemplateProgress = {}  # type: ignore[typeddict-item]
    child_resources_succeeded = el.find("ResourcesSucceeded")
    if child_resources_succeeded is not None:
        out["resources_succeeded"] = int(child_resources_succeeded.text or "")
    child_resources_failed = el.find("ResourcesFailed")
    if child_resources_failed is not None:
        out["resources_failed"] = int(child_resources_failed.text or "")
    child_resources_processing = el.find("ResourcesProcessing")
    if child_resources_processing is not None:
        out["resources_processing"] = int(child_resources_processing.text or "")
    child_resources_pending = el.find("ResourcesPending")
    if child_resources_pending is not None:
        out["resources_pending"] = int(child_resources_pending.text or "")
    return out
