"""Generated from Smithy shape ``com.amazonaws.controlcatalog#DomainResourceFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controlcatalog.types.domain_arn


class DomainResourceFilter(TypedDict, closed=True):
    arn: NotRequired["capo_controlcatalog.types.domain_arn.DomainArn"]
    """<p>The Amazon Resource Name (ARN) of the domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DomainResourceFilter) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    return out
