"""Generated from Smithy shape ``com.amazonaws.voiceid#DescribeDomainResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.domain


class DescribeDomainResponse(TypedDict, closed=True):
    domain: NotRequired["capo_voice_id.types.domain.Domain"]
    """<p>Information about the specified domain.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeDomainResponse:
    out: DescribeDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("Domain") is not None:
        import capo_voice_id.types.domain

        out["domain"] = capo_voice_id.types.domain._deserialize_aws_json_1_0(
            data["Domain"]
        )
    return out


def _redact_sensitive(value: DescribeDomainResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "domain" in value:
        import capo_voice_id.types.domain

        out["domain"] = capo_voice_id.types.domain._redact_sensitive(value["domain"])
    return out
