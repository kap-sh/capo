"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AutoRemediation``."""

from typing_extensions import NotRequired, TypedDict


class AutoRemediation(TypedDict, closed=True):
    deep_link: NotRequired["str"]
    """<p>A deep link to the SSM runbook execution page in the AWS Management Console for this resource, with the execution parameters prefilled.</p>"""
    cli_command: NotRequired["str"]
    """<p>The AWS CLI command that triggers the same SSM runbook execution for this resource. You can copy and run this command as-is.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutoRemediation:
    out: AutoRemediation = {}  # type: ignore[typeddict-item]
    if data.get("deepLink") is not None:
        out["deep_link"] = data["deepLink"]
    if data.get("cliCommand") is not None:
        out["cli_command"] = data["cliCommand"]
    return out
