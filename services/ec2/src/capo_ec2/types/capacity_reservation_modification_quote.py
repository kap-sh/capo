"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationModificationQuote``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_id
    import capo_ec2.types.capacity_reservation_modification_quote_id
    import capo_ec2.types.capacity_reservation_modification_quote_state
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.modification_quote_current_configuration
    import capo_ec2.types.modification_terms
    import capo_ec2.types.tag_list


class CapacityReservationModificationQuote(TypedDict, closed=True):
    capacity_reservation_modification_quote_id: NotRequired[
        "capo_ec2.types.capacity_reservation_modification_quote_id.CapacityReservationModificationQuoteId"
    ]
    """<p>The ID of the modification quote.</p>"""
    capacity_reservation_id: NotRequired[
        "capo_ec2.types.capacity_reservation_id.CapacityReservationId"
    ]
    """<p>The ID of the Capacity Reservation associated with the modification quote.</p>"""
    create_time: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p>The date and time at which the modification quote was created.</p>"""
    expiration_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The date and time at which the modification quote expires.</p>"""
    quote_state: NotRequired[
        "capo_ec2.types.capacity_reservation_modification_quote_state.CapacityReservationModificationQuoteState"
    ]
    """<p>The state of the modification quote itself. Possible values are:</p> <ul> <li> <p> <code>active</code> - The quote can still be used.</p> </li> <li> <p> <code>expired</code> - The quote can no longer be used. A quote becomes <code>expired</code> at its <code>expirationTime</code>.</p> </li> </ul>"""
    current_configuration: NotRequired[
        "capo_ec2.types.modification_quote_current_configuration.ModificationQuoteCurrentConfiguration"
    ]
    """<p>The configuration that the Capacity Reservation has at the time the quote was generated.</p>"""
    modification_terms: NotRequired[
        "capo_ec2.types.modification_terms.ModificationTerms"
    ]
    """<p>The terms of the modification, including the configuration that the Capacity Reservation will have if you accept them by using <code>ModifyCapacityReservation</code>.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the modification quote.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityReservationModificationQuote:
    out: CapacityReservationModificationQuote = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_modification_quote_id = el.find(
        "capacityReservationModificationQuoteId"
    )
    if child_capacity_reservation_modification_quote_id is not None:
        out["capacity_reservation_modification_quote_id"] = str(
            child_capacity_reservation_modification_quote_id.text or ""
        )
    child_capacity_reservation_id = el.find("capacityReservationId")
    if child_capacity_reservation_id is not None:
        out["capacity_reservation_id"] = str(child_capacity_reservation_id.text or "")
    child_create_time = el.find("createTime")
    if child_create_time is not None:
        import capo_ec2.types.millisecond_date_time

        out["create_time"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_create_time
            )
        )
    child_expiration_time = el.find("expirationTime")
    if child_expiration_time is not None:
        import capo_ec2.types.millisecond_date_time

        out["expiration_time"] = (
            capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
                child_expiration_time
            )
        )
    child_quote_state = el.find("quoteState")
    if child_quote_state is not None:
        import capo_ec2.types.capacity_reservation_modification_quote_state

        out["quote_state"] = (
            capo_ec2.types.capacity_reservation_modification_quote_state._deserialize_ec2_query(
                child_quote_state
            )
        )
    child_current_configuration = el.find("currentConfiguration")
    if child_current_configuration is not None:
        import capo_ec2.types.modification_quote_current_configuration

        out["current_configuration"] = (
            capo_ec2.types.modification_quote_current_configuration._deserialize_ec2_query(
                child_current_configuration
            )
        )
    child_modification_terms = el.find("modificationTerms")
    if child_modification_terms is not None:
        import capo_ec2.types.modification_terms

        out["modification_terms"] = (
            capo_ec2.types.modification_terms._deserialize_ec2_query(
                child_modification_terms
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
