"""Generated from Smithy shape ``com.amazonaws.route53resolver#CreateOutpostResolverResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.outpost_resolver


class CreateOutpostResolverResponse(TypedDict, closed=True):
    outpost_resolver: NotRequired[
        "capo_route53resolver.types.outpost_resolver.OutpostResolver"
    ]
    """<p>Information about the <code>CreateOutpostResolver</code> request, including the status of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateOutpostResolverResponse:
    out: CreateOutpostResolverResponse = {}  # type: ignore[typeddict-item]
    if data.get("OutpostResolver") is not None:
        import capo_route53resolver.types.outpost_resolver

        out["outpost_resolver"] = (
            capo_route53resolver.types.outpost_resolver._deserialize_aws_json_1_1(
                data["OutpostResolver"]
            )
        )
    return out
