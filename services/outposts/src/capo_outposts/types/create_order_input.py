"""Generated from Smithy shape ``com.amazonaws.outposts#CreateOrderInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.line_item_request_list_definition
    import capo_outposts.types.outpost_identifier
    import capo_outposts.types.payment_option
    import capo_outposts.types.payment_term
    import capo_outposts.types.quote_identifier
    import capo_outposts.types.quote_option_identifier


class CreateOrderInput(TypedDict, closed=True):
    outpost_identifier: "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    """<p> The ID or the Amazon Resource Name (ARN) of the Outpost. </p>"""
    quote_identifier: NotRequired[
        "capo_outposts.types.quote_identifier.QuoteIdentifier"
    ]
    """<p>The ID of the quote to use for the order.</p>"""
    quote_option_identifier: NotRequired[
        "capo_outposts.types.quote_option_identifier.QuoteOptionIdentifier"
    ]
    """<p>The ID of the quote option to use for the order.</p>"""
    line_items: NotRequired[
        "capo_outposts.types.line_item_request_list_definition.LineItemRequestListDefinition"
    ]
    """<p>The line items that make up the order.</p>"""
    payment_option: "capo_outposts.types.payment_option.PaymentOption"
    """<p>The payment option.</p>"""
    payment_term: NotRequired["capo_outposts.types.payment_term.PaymentTerm"]
    """<p>The payment terms.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOrderInput) -> dict:
    out: dict = {}
    out["OutpostIdentifier"] = value["outpost_identifier"]
    if "quote_identifier" in value:
        out["QuoteIdentifier"] = value["quote_identifier"]
    if "quote_option_identifier" in value:
        out["QuoteOptionIdentifier"] = value["quote_option_identifier"]
    if "line_items" in value:
        import capo_outposts.types.line_item_request_list_definition

        out["LineItems"] = (
            capo_outposts.types.line_item_request_list_definition._serialize_json(
                value["line_items"]
            )
        )
    import capo_outposts.types.payment_option

    out["PaymentOption"] = capo_outposts.types.payment_option._serialize_json(
        value["payment_option"]
    )
    if "payment_term" in value:
        import capo_outposts.types.payment_term

        out["PaymentTerm"] = capo_outposts.types.payment_term._serialize_json(
            value["payment_term"]
        )
    return out
