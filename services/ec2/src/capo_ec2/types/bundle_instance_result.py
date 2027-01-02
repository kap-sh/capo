"""Generated from Smithy shape ``com.amazonaws.ec2#BundleInstanceResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.bundle_task


class BundleInstanceResult(TypedDict, closed=True):
    bundle_task: NotRequired["capo_ec2.types.bundle_task.BundleTask"]
    """<p>Information about the bundle task.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> BundleInstanceResult:
    out: BundleInstanceResult = {}  # type: ignore[typeddict-item]
    child_bundle_task = el.find("bundleInstanceTask")
    if child_bundle_task is not None:
        import capo_ec2.types.bundle_task

        out["bundle_task"] = capo_ec2.types.bundle_task._deserialize_ec2_query(
            child_bundle_task
        )
    return out


def _redact_sensitive(value: BundleInstanceResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bundle_task" in value:
        import capo_ec2.types.bundle_task

        out["bundle_task"] = capo_ec2.types.bundle_task._redact_sensitive(
            value["bundle_task"]
        )
    return out
