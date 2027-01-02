"""Generated from Smithy shape ``com.amazonaws.ec2#ApplicationStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.summary_status


class ApplicationStatusSummary(TypedDict, closed=True):
    status: NotRequired["capo_ec2.types.summary_status.SummaryStatus"]
    """<p>The current status.</p>"""
    impaired_since: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The date and time when the application status became impaired.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ApplicationStatusSummary:
    out: ApplicationStatusSummary = {}  # type: ignore[typeddict-item]
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.summary_status

        out["status"] = capo_ec2.types.summary_status._deserialize_ec2_query(
            child_status
        )
    child_impaired_since = el.find("impairedSince")
    if child_impaired_since is not None:
        import capo_ec2.types.millisecond_date_time

        out["impaired_since"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_impaired_since
            )
        )
    return out
