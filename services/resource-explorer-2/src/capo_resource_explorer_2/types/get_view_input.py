"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#GetViewInput``."""

from typing_extensions import TypedDict


class GetViewInput(TypedDict, closed=True):
    view_arn: "str"
    """<p>The <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon resource name (ARN)</a> of the view that you want information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetViewInput) -> dict:
    out: dict = {}
    out["ViewArn"] = value["view_arn"]
    return out
