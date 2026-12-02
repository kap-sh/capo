"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type a specialization is categorized under. This field has one of the following values:</p> <dl> <dt>INDUSTRY</dt> <dd> <p>An industry specialization.</p> </dd> <dt>SERVICES</dt> <dd> <p>A services specialization.</p> </dd> <dt>USE_CASE</dt> <dd> <p>A use-case specialization.</p> </dd> </dl>"""
SpecializationType: TypeAlias = Literal[
    "USE_CASE",
    "INDUSTRY",
    "SERVICES",
]


# --- restJson1 ser/de ---
def serialize_json(value: SpecializationType) -> str:
    return value


def deserialize_json(data: str) -> SpecializationType:
    return cast(SpecializationType, data)
