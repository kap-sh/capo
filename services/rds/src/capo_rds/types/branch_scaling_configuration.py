"""Generated from Smithy shape ``com.amazonaws.rds#BranchScalingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.double_optional
    import capo_rds.types.integer_optional


class BranchScalingConfiguration(TypedDict, closed=True):
    max_capacity: NotRequired["capo_rds.types.double_optional.DoubleOptional"]
    """<p>The maximum capacity of the branch, in Aurora capacity units (ACUs).</p> <p>Default: 16</p> <p>The following constraints apply to this parameter:</p> <ul> <li> <p>Must be a value from 1 to 64, in steps of 0.5.</p> </li> <li> <p>For a free plan account, must be a value from 1 to 4. The default is 4.</p> </li> </ul>"""
    seconds_until_auto_pause: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of seconds the branch can be idle before it pauses.</p> <p>Default: 300 (5 minutes)</p> <p>Constraints: Must be a value from 300 (5 minutes) to 86400 (24 hours).</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BranchScalingConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "max_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}MaxCapacity",
                (
                    "NaN"
                    if value["max_capacity"] != value["max_capacity"]
                    else "Infinity"
                    if value["max_capacity"] == float("inf")
                    else "-Infinity"
                    if value["max_capacity"] == float("-inf")
                    else str(value["max_capacity"])
                ),
            )
        )
    if "seconds_until_auto_pause" in value:
        pairs.append(
            (
                f"{key_prefix}SecondsUntilAutoPause",
                str(value["seconds_until_auto_pause"]),
            )
        )


def _deserialize_query(el: Element) -> BranchScalingConfiguration:
    out: BranchScalingConfiguration = {}  # type: ignore[typeddict-item]
    child_max_capacity = el.find("MaxCapacity")
    if child_max_capacity is not None:
        out["max_capacity"] = float(child_max_capacity.text or "")
    child_seconds_until_auto_pause = el.find("SecondsUntilAutoPause")
    if child_seconds_until_auto_pause is not None:
        out["seconds_until_auto_pause"] = int(child_seconds_until_auto_pause.text or "")
    return out
