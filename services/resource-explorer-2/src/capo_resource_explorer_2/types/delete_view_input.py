"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#DeleteViewInput``."""

from typing_extensions import TypedDict


class DeleteViewInput(TypedDict, closed=True):
    view_arn: "str"
    """<p>The <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon resource name (ARN)</a> of the view that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteViewInput) -> dict:
    out: dict = {}
    out["ViewArn"] = value["view_arn"]
    return out
