"""Generated from Smithy shape ``com.amazonaws.ssm#GetDefaultPatchBaselineRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.operating_system


class GetDefaultPatchBaselineRequest(TypedDict, closed=True):
    operating_system: NotRequired["capo_ssm.types.operating_system.OperatingSystem"]
    """<p>Returns the default patch baseline for the specified operating system.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDefaultPatchBaselineRequest) -> dict:
    out: dict = {}
    if "operating_system" in value:
        import capo_ssm.types.operating_system

        out["OperatingSystem"] = (
            capo_ssm.types.operating_system._serialize_aws_json_1_1(
                value["operating_system"]
            )
        )
    return out
