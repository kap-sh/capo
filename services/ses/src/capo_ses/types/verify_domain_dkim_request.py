"""Generated from Smithy shape ``com.amazonaws.ses#VerifyDomainDkimRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.domain


class VerifyDomainDkimRequest(TypedDict, closed=True):
    domain: "capo_ses.types.domain.Domain"
    """<p>The name of the domain to be verified for Easy DKIM signing.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: VerifyDomainDkimRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Domain", str(value["domain"])))
