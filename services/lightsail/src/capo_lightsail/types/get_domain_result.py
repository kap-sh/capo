"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.domain


class GetDomainResult(TypedDict, closed=True):
    domain: NotRequired["capo_lightsail.types.domain.Domain"]
    """<p>An array of key-value pairs containing information about your get domain request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDomainResult:
    out: GetDomainResult = {}  # type: ignore[typeddict-item]
    if data.get("domain") is not None:
        import capo_lightsail.types.domain

        out["domain"] = capo_lightsail.types.domain._deserialize_aws_json_1_1(
            data["domain"]
        )
    return out
