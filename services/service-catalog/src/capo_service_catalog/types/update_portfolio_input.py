"""Generated from Smithy shape ``com.amazonaws.servicecatalog#UpdatePortfolioInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.accept_language
    import capo_service_catalog.types.add_tags
    import capo_service_catalog.types.id
    import capo_service_catalog.types.portfolio_description
    import capo_service_catalog.types.portfolio_display_name
    import capo_service_catalog.types.provider_name
    import capo_service_catalog.types.tag_keys


class UpdatePortfolioInput(TypedDict, closed=True):
    accept_language: NotRequired[
        "capo_service_catalog.types.accept_language.AcceptLanguage"
    ]
    """<p>The language code.</p> <ul> <li> <p> <code>jp</code> - Japanese</p> </li> <li> <p> <code>zh</code> - Chinese</p> </li> </ul>"""
    id: "capo_service_catalog.types.id.Id"
    """<p>The portfolio identifier.</p>"""
    display_name: NotRequired[
        "capo_service_catalog.types.portfolio_display_name.PortfolioDisplayName"
    ]
    """<p>The name to use for display purposes.</p>"""
    description: NotRequired[
        "capo_service_catalog.types.portfolio_description.PortfolioDescription"
    ]
    """<p>The updated description of the portfolio.</p>"""
    provider_name: NotRequired["capo_service_catalog.types.provider_name.ProviderName"]
    """<p>The updated name of the portfolio provider.</p>"""
    add_tags: NotRequired["capo_service_catalog.types.add_tags.AddTags"]
    """<p>The tags to add.</p>"""
    remove_tags: NotRequired["capo_service_catalog.types.tag_keys.TagKeys"]
    """<p>The tags to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdatePortfolioInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["Id"] = value["id"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "provider_name" in value:
        out["ProviderName"] = value["provider_name"]
    if "add_tags" in value:
        import capo_service_catalog.types.add_tags

        out["AddTags"] = capo_service_catalog.types.add_tags._serialize_aws_json_1_1(
            value["add_tags"]
        )
    if "remove_tags" in value:
        import capo_service_catalog.types.tag_keys

        out["RemoveTags"] = capo_service_catalog.types.tag_keys._serialize_aws_json_1_1(
            value["remove_tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePortfolioInput) -> dict:
    out: dict = {}
    if "accept_language" in value:
        out["AcceptLanguage"] = value["accept_language"]
    out["Id"] = value["id"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "provider_name" in value:
        out["ProviderName"] = value["provider_name"]
    if "add_tags" in value:
        import capo_service_catalog.types.add_tags

        out["AddTags"] = capo_service_catalog.types.add_tags._serialize_cbor(
            value["add_tags"]
        )
    if "remove_tags" in value:
        import capo_service_catalog.types.tag_keys

        out["RemoveTags"] = capo_service_catalog.types.tag_keys._serialize_cbor(
            value["remove_tags"]
        )
    return out
