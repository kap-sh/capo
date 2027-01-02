"""Generated from Smithy shape ``com.amazonaws.cloudformation#ParameterConstraints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.allowed_values


class ParameterConstraints(TypedDict, closed=True):
    allowed_values: NotRequired[
        "capo_cloudformation.types.allowed_values.AllowedValues"
    ]
    """<p>A list of values that are permitted for a parameter.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ParameterConstraints:
    out: ParameterConstraints = {}  # type: ignore[typeddict-item]
    child_allowed_values = el.find("AllowedValues")
    if child_allowed_values is not None:
        import capo_cloudformation.types.allowed_values

        out["allowed_values"] = (
            capo_cloudformation.types.allowed_values._deserialize_query(
                child_allowed_values
            )
        )
    return out
