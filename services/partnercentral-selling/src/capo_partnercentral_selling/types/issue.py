"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#Issue``."""

from typing_extensions import NotRequired, TypedDict


class Issue(TypedDict, closed=True):
    severity: NotRequired["str"]
    """<p>The severity of the issue.</p>"""
    code: NotRequired["str"]
    """<p>A code that identifies the type of issue.</p>"""
    message: NotRequired["str"]
    """<p>A description of the issue.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Issue) -> dict:
    out: dict = {}
    if "severity" in value:
        out["Severity"] = value["severity"]
    if "code" in value:
        out["Code"] = value["code"]
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_0(data: dict) -> Issue:
    out: Issue = {}  # type: ignore[typeddict-item]
    if data.get("Severity") is not None:
        out["severity"] = data["Severity"]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
