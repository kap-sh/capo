"""Generated from Smithy shape ``com.amazonaws.servicecatalog#CreatePortfolioInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.add_tags
    import capo_service_catalog.types.idempotency_token
    import capo_service_catalog.types.portfolio_description
    import capo_service_catalog.types.portfolio_display_name
    import capo_service_catalog.types.provider_name


class CreatePortfolioInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    display_name: (
        "capo_service_catalog.types.portfolio_display_name.PortfolioDisplayName"
    )
    """<p>The name to use for display purposes.</p>"""
    description: NotRequired[
        "capo_service_catalog.types.portfolio_description.PortfolioDescription"
    ]
    """<p>The description of the portfolio.</p>"""
    provider_name: "capo_service_catalog.types.provider_name.ProviderName"
    """<p>The name of the portfolio provider.</p>"""
    tags: NotRequired["capo_service_catalog.types.add_tags.AddTags"]
    """<p>One or more tags.</p>"""
    idempotency_token: "capo_service_catalog.types.idempotency_token.IdempotencyToken"
    """<p>A unique identifier that you provide to ensure idempotency. If multiple requests differ only by the idempotency token, the same response is returned for each repeated request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePortfolioInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["ProviderName"] = value["provider_name"]
    if "tags" in value:
        import capo_service_catalog.types.add_tags

        out["Tags"] = capo_service_catalog.types.add_tags._serialize_aws_json_1_1(
            value["tags"]
        )
    out["IdempotencyToken"] = value["idempotency_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreatePortfolioInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["ProviderName"] = value["provider_name"]
    if "tags" in value:
        import capo_service_catalog.types.add_tags

        out["Tags"] = capo_service_catalog.types.add_tags._serialize_cbor(value["tags"])
    out["IdempotencyToken"] = value["idempotency_token"]
    return out
