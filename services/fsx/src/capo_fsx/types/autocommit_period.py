"""Generated from Smithy shape ``com.amazonaws.fsx#AutocommitPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.autocommit_period_type
    import capo_fsx.types.autocommit_period_value


class AutocommitPeriod(TypedDict, closed=True):
    type: NotRequired["capo_fsx.types.autocommit_period_type.AutocommitPeriodType"]
    """<p>Defines the type of time for the autocommit period of a file in an FSx for ONTAP SnapLock volume. Setting this value to <code>NONE</code> disables autocommit. The default value is <code>NONE</code>. </p>"""
    value: NotRequired["capo_fsx.types.autocommit_period_value.AutocommitPeriodValue"]
    """<p>Defines the amount of time for the autocommit period of a file in an FSx for ONTAP SnapLock volume. The following ranges are valid: </p> <ul> <li> <p> <code>Minutes</code>: 5 - 65,535</p> </li> <li> <p> <code>Hours</code>: 1 - 65,535</p> </li> <li> <p> <code>Days</code>: 1 - 3,650</p> </li> <li> <p> <code>Months</code>: 1 - 120</p> </li> <li> <p> <code>Years</code>: 1 - 10</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutocommitPeriod) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_fsx.types.autocommit_period_type

        out["Type"] = capo_fsx.types.autocommit_period_type._serialize_aws_json_1_1(
            value["type"]
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AutocommitPeriod:
    out: AutocommitPeriod = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_fsx.types.autocommit_period_type

        out["type"] = capo_fsx.types.autocommit_period_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
