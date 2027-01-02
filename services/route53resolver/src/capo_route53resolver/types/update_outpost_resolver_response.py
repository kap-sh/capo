"""Generated from Smithy shape ``com.amazonaws.route53resolver#UpdateOutpostResolverResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.outpost_resolver


class UpdateOutpostResolverResponse(TypedDict, closed=True):
    outpost_resolver: NotRequired[
        "capo_route53resolver.types.outpost_resolver.OutpostResolver"
    ]
    """<p>The response to an <code>UpdateOutpostResolver</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateOutpostResolverResponse:
    out: UpdateOutpostResolverResponse = {}  # type: ignore[typeddict-item]
    if data.get("OutpostResolver") is not None:
        import capo_route53resolver.types.outpost_resolver

        out["outpost_resolver"] = (
            capo_route53resolver.types.outpost_resolver._deserialize_aws_json_1_1(
                data["OutpostResolver"]
            )
        )
    return out
