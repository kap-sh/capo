"""Generated from Smithy shape ``com.amazonaws.ec2#ThroughResourcesStatement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.resource_statement


class ThroughResourcesStatement(TypedDict, closed=True):
    resource_statement: NotRequired[
        "capo_ec2.types.resource_statement.ResourceStatement"
    ]
    """<p>The resource statement.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ThroughResourcesStatement:
    out: ThroughResourcesStatement = {}  # type: ignore[typeddict-item]
    child_resource_statement = el.find("resourceStatement")
    if child_resource_statement is not None:
        import capo_ec2.types.resource_statement

        out["resource_statement"] = (
            capo_ec2.types.resource_statement._deserialize_ec2_query(
                child_resource_statement
            )
        )
    return out
