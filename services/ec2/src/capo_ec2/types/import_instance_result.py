"""Generated from Smithy shape ``com.amazonaws.ec2#ImportInstanceResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.conversion_task


class ImportInstanceResult(TypedDict, closed=True):
    conversion_task: NotRequired["capo_ec2.types.conversion_task.ConversionTask"]
    """<p>Information about the conversion task.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImportInstanceResult:
    out: ImportInstanceResult = {}  # type: ignore[typeddict-item]
    child_conversion_task = el.find("conversionTask")
    if child_conversion_task is not None:
        import capo_ec2.types.conversion_task

        out["conversion_task"] = capo_ec2.types.conversion_task._deserialize_ec2_query(
            child_conversion_task
        )
    return out


def _redact_sensitive(value: ImportInstanceResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "conversion_task" in value:
        import capo_ec2.types.conversion_task

        out["conversion_task"] = capo_ec2.types.conversion_task._redact_sensitive(
            value["conversion_task"]
        )
    return out
