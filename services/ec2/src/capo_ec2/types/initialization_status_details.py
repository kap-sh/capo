"""Generated from Smithy shape ``com.amazonaws.ec2#InitializationStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.initialization_type
    import capo_ec2.types.long


class InitializationStatusDetails(TypedDict, closed=True):
    initialization_type: NotRequired[
        "capo_ec2.types.initialization_type.InitializationType"
    ]
    """<p>The method used for volume initialization. Possible values include:</p> <ul> <li> <p> <code>default</code> - Volume initialized using the default volume initialization rate or fast snapshot restore.</p> </li> <li> <p> <code>provisioned-rate</code> - Volume initialized using an Amazon EBS Provisioned Rate for Volume Initialization.</p> </li> <li> <p> <code>volume-copy</code> - Volume copy initialized at the rate for volume copies.</p> </li> </ul>"""
    progress: NotRequired["capo_ec2.types.long.Long"]
    """<p>The current volume initialization progress as a percentage (0-100). Returns <code>100</code> when volume initialization has completed.</p>"""
    estimated_time_to_complete_in_seconds: NotRequired["capo_ec2.types.long.Long"]
    """<p>The estimated remaining time, in seconds, for volume initialization to complete. Returns <code>0</code> when volume initialization has completed.</p> <p>Only available for volumes created with Amazon EBS Provisioned Rate for Volume Initialization.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InitializationStatusDetails:
    out: InitializationStatusDetails = {}  # type: ignore[typeddict-item]
    child_initialization_type = el.find("initializationType")
    if child_initialization_type is not None:
        import capo_ec2.types.initialization_type

        out["initialization_type"] = (
            capo_ec2.types.initialization_type._deserialize_ec2_query(
                child_initialization_type
            )
        )
    child_progress = el.find("progress")
    if child_progress is not None:
        out["progress"] = int(child_progress.text or "")
    child_estimated_time_to_complete_in_seconds = el.find(
        "estimatedTimeToCompleteInSeconds"
    )
    if child_estimated_time_to_complete_in_seconds is not None:
        out["estimated_time_to_complete_in_seconds"] = int(
            child_estimated_time_to_complete_in_seconds.text or ""
        )
    return out
