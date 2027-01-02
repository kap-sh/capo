"""Generated from Smithy shape ``com.amazonaws.quicksight#KbDayOfWeek``."""

from typing import Literal, TypeAlias, cast

"""<p>The day of the week on which a weekly refresh runs. Valid values include:</p> <ul> <li> <p> <code>SUNDAY</code> </p> </li> <li> <p> <code>MONDAY</code> </p> </li> <li> <p> <code>TUESDAY</code> </p> </li> <li> <p> <code>WEDNESDAY</code> </p> </li> <li> <p> <code>THURSDAY</code> </p> </li> <li> <p> <code>FRIDAY</code> </p> </li> <li> <p> <code>SATURDAY</code> </p> </li> </ul>"""
KbDayOfWeek: TypeAlias = Literal[
    "SUNDAY",
    "MONDAY",
    "TUESDAY",
    "WEDNESDAY",
    "THURSDAY",
    "FRIDAY",
    "SATURDAY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KbDayOfWeek) -> str:
    return value


def _deserialize_json(data: str) -> KbDayOfWeek:
    return cast(KbDayOfWeek, data)
