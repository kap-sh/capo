"""Generated from Smithy shape ``com.amazonaws.voiceid#DeleteDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.domain_id


class DeleteDomainRequest(TypedDict, closed=True):
    domain_id: "capo_voice_id.types.domain_id.DomainId"
    """<p>The identifier of the domain you want to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteDomainRequest) -> dict:
    out: dict = {}
    out["DomainId"] = value["domain_id"]
    return out
