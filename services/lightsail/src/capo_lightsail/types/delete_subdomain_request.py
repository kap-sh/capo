"""Generated from Smithy shape ``com.amazonaws.lightsail#DeleteSubdomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.string


class DeleteSubdomainRequest(TypedDict, closed=True):
    subdomain_name: "capo_lightsail.types.string.string"
    """<p>The subdomain to delete (for example, <code>mysite</code> or <code>blog.mysite</code>), not its web address.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSubdomainRequest) -> dict:
    out: dict = {}
    out["subdomainName"] = value["subdomain_name"]
    return out
