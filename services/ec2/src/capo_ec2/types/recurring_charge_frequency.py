"""Generated from Smithy shape ``com.amazonaws.ec2#RecurringChargeFrequency``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RecurringChargeFrequency: TypeAlias = Literal["Hourly",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RecurringChargeFrequency:
    return cast(RecurringChargeFrequency, text)


def _deserialize_ec2_query(el: Element) -> RecurringChargeFrequency:
    return _from_ec2_query_text(el.text or "")
