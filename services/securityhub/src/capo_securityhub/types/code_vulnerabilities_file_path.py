"""Generated from Smithy shape ``com.amazonaws.securityhub#CodeVulnerabilitiesFilePath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class CodeVulnerabilitiesFilePath(TypedDict, closed=True):
    end_line: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The line number of the last line of code in which the vulnerability is located. </p>"""
    file_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The name of the file in which the code vulnerability is located. </p>"""
    file_path: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The file path to the code in which the vulnerability is located. </p>"""
    start_line: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The line number of the first line of code in which the vulnerability is located. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeVulnerabilitiesFilePath) -> dict:
    out: dict = {}
    if "end_line" in value:
        out["EndLine"] = value["end_line"]
    if "file_name" in value:
        out["FileName"] = value["file_name"]
    if "file_path" in value:
        out["FilePath"] = value["file_path"]
    if "start_line" in value:
        out["StartLine"] = value["start_line"]
    return out


def _deserialize_json(data: dict) -> CodeVulnerabilitiesFilePath:
    out: CodeVulnerabilitiesFilePath = {}  # type: ignore[typeddict-item]
    if data.get("EndLine") is not None:
        out["end_line"] = data["EndLine"]
    if data.get("FileName") is not None:
        out["file_name"] = data["FileName"]
    if data.get("FilePath") is not None:
        out["file_path"] = data["FilePath"]
    if data.get("StartLine") is not None:
        out["start_line"] = data["StartLine"]
    return out
