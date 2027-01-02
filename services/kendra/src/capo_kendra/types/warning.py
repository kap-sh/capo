"""Generated from Smithy shape ``com.amazonaws.kendra#Warning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.warning_code
    import capo_kendra.types.warning_message


class Warning(TypedDict, closed=True):
    message: NotRequired["capo_kendra.types.warning_message.WarningMessage"]
    """<p>The message that explains the problem with the query.</p>"""
    code: NotRequired["capo_kendra.types.warning_code.WarningCode"]
    """<p>The code used to show the type of warning for the query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Warning:
    out: Warning = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Code") is not None:
        import capo_kendra.types.warning_code

        out["code"] = capo_kendra.types.warning_code._deserialize_aws_json_1_1(
            data["Code"]
        )
    return out
